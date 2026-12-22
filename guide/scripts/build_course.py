# -*- coding: utf-8 -*-
"""Step 3: Merge course extras (A1 missing vocab w601+, extra grammar, start plan,
stroke order, similar sounds, dialogues, culture facts) into data.json.
Preserves all existing lesson IDs and w001-w600 IDs untouched."""
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(Path(__file__).resolve().parent))

from build_dataset import decompose_hangul, clean_ru, end_punct
from curriculum_extras import (
    EXTRA_LESSONS,
    INTENTIONAL_DUPLICATES,
    EXTRA_GRAMMAR_GROUPS,
    EXTRA_GRAMMAR,
    START_PLAN,
    STROKE_ORDER,
    SIMILAR_SOUNDS,
    DIALOGUES,
    CULTURE_CATEGORIES,
    CULTURE_FACTS,
)

# Audio clips whose underlying text changed and should be regenerated before playing
STALE_AUDIO = set()


def main():
    data = json.load(open(ROOT / "data.json", encoding="utf-8"))

    # Idempotency: strip anything previously added by build_course.py
    base_lessons = [l for l in data["lessons"] if l["num"] <= 24]
    base_words = [w for w in data["words"] if int(w["id"][1:]) <= 600]
    base_g_ids = {f"g{i:02d}" for i in range(1, 25)}
    base_grammar_groups = [g for g in data["grammar_groups"] if g["id"] != "foundations"]
    base_grammar = [g for g in data["grammar"] if g["id"] in base_g_ids]

    # Ensure explicit level and display order on base lessons
    for l in base_lessons:
        l["level"] = "A1" if l["num"] <= 12 else "A2"
        l["order"] = float(l["num"])
    for w in base_words:
        if "level" not in w:
            w["level"] = "A1"

    # Append new A1 lessons with IDs starting at w601
    seen = {w["ko"]: w["l"] for w in base_words}
    new_lessons_meta = []
    new_words = []
    wid = 601
    unexpected_dups = []
    intentional_seen = []

    for l in EXTRA_LESSONS:
        new_lessons_meta.append({
            "id": l["id"],
            "num": l["num"],
            "order": float(l["order"]),
            "title": l["title"],
            "ko_title": l["ko_title"],
            "desc": l["desc"],
            "level": l["level"],
            "count": len(l["words"]),
        })
        for row in l["words"]:
            ko, tr, ru, note, ex_ko, ex_tr, ex_ru = row
            if ko in seen:
                tup = (ko, seen[ko], l["id"])
                if tup in INTENTIONAL_DUPLICATES:
                    intentional_seen.append(tup)
                else:
                    unexpected_dups.append(tup)
            seen[ko] = l["id"]
            item_id = f"w{wid:03d}"
            new_words.append({
                "id": item_id,
                "l": l["id"],
                "level": l["level"],
                "ko": ko,
                "tr": tr,
                "ru": ru,
                "j": decompose_hangul(ko),
                "note": note,
                "ex": {"ko": ex_ko, "tr": ex_tr, "ru": ex_ru},
                "audio": {
                    "ko_word": f"audio/ko/{l['id']}_w_{item_id}.mp3",
                    "ko_ex": f"audio/ko/{l['id']}_e_{item_id}.mp3",
                    "ru_word": f"audio/ru/{l['id']}_w_{item_id}.mp3",
                },
            })
            wid += 1

    # Merge grammar
    extra_grammar_with_audio = []
    for g in EXTRA_GRAMMAR:
        gc = dict(g)
        exs = []
        for idx, ex in enumerate(g["examples"], 1):
            e = dict(ex)
            e["audio"] = f"audio/ko/g_{g['id']}_{idx}.mp3"
            exs.append(e)
        gc["examples"] = exs
        extra_grammar_with_audio.append(gc)

    # Attach stroke order directly to hangul entries
    for h in data["hangul"]:
        h["stroke"] = STROKE_ORDER.get(h["ch"], "")

    # Update data
    data["lessons"] = base_lessons + new_lessons_meta
    data["words"] = base_words + new_words
    data["grammar_groups"] = base_grammar_groups + EXTRA_GRAMMAR_GROUPS
    data["grammar"] = base_grammar + extra_grammar_with_audio
    data["start_plan"] = START_PLAN
    data["similar_sounds"] = SIMILAR_SOUNDS
    data["dialogues"] = DIALOGUES
    data["culture_categories"] = CULTURE_CATEGORIES
    data["culture_facts"] = CULTURE_FACTS

    # Verify all referenced audio paths on disk & build missing_audio list
    all_audio_paths = set()
    for h in data["hangul"]:
        all_audio_paths.add(f"audio/ko/h_{h['id']}.mp3")
        all_audio_paths.add(f"audio/ru/h_{h['id']}.mp3")
    for b in data["batchim_groups"]:
        all_audio_paths.add(f"audio/ko/b_{b['id']}.mp3")
    for idx in range(1, len(data["double_batchim"]) + 1):
        all_audio_paths.add(f"audio/ko/b_db{idx:02d}.mp3")
    for r in data["reading_rules"]:
        for i in range(1, len(r["examples"]) + 1):
            all_audio_paths.add(f"audio/ko/r_{r['id']}_{i}.mp3")
    for g in data["grammar"]:
        for ex in g["examples"]:
            if ex.get("audio"):
                all_audio_paths.add(ex["audio"])
    for w in data["words"]:
        for k in ("ko_word", "ko_ex", "ru_word"):
            if w["audio"].get(k):
                all_audio_paths.add(w["audio"][k])
    for s in data["similar_sounds"]:
        for it in s["items"]:
            if it.get("audio"):
                all_audio_paths.add(it["audio"])

    missing_audio = sorted(
        p for p in all_audio_paths if (p in STALE_AUDIO) or not (ROOT / p).exists()
    )
    data["missing_audio"] = missing_audio

    # Write updated data.json
    (ROOT / "data.json").write_text(json.dumps(data, ensure_ascii=False, indent=2), encoding="utf-8")

    # Build optional audio script list for future ElevenLabs generation (NOT executed automatically!)
    extra_batches = []
    for l in new_lessons_meta:
        lid = l["id"]
        lw = [w for w in new_words if w["l"] == lid]
        extra_batches.append({
            "key": f"{lid}_ko_words", "lang": "ko", "kind": "lesson_words", "lesson": lid,
            "items": [w["id"] for w in lw],
            "prompt": " [long pause] ".join([end_punct(w["ko"]) for w in lw]),
        })
        extra_batches.append({
            "key": f"{lid}_ko_ex", "lang": "ko", "kind": "lesson_ex", "lesson": lid,
            "items": [w["id"] for w in lw],
            "prompt": " [long pause] ".join([end_punct(w["ex"]["ko"]) for w in lw]),
        })
        extra_batches.append({
            "key": f"{lid}_ru_words", "lang": "ru", "kind": "lesson_ru", "lesson": lid,
            "items": [w["id"] for w in lw],
            "prompt": " [long pause] ".join([end_punct(clean_ru(w["ru"])) for w in lw]),
        })
    (ROOT / "scripts" / "audio_scripts_extras.json").write_text(
        json.dumps(extra_batches, ensure_ascii=False, indent=2), encoding="utf-8"
    )

    # Validation: check for Latin letters in transcriptions
    latin_issues = []
    def check_tr(ctx, s):
        if re.search(r"[A-Za-z]", s or ""):
            latin_issues.append((ctx, s))

    for w in data["words"]:
        check_tr(f"{w['id']} {w['ko']}", w["tr"])
        check_tr(f"{w['id']} ex", w["ex"]["tr"])
    for g in data["grammar"]:
        for i, ex in enumerate(g["examples"], 1):
            check_tr(f"{g['id']} ex{i}", ex["tr"])
    for d in data["dialogues"]:
        for i, ln in enumerate(d["lines"], 1):
            check_tr(f"{d['id']} line{i}", ln["tr"])
    for r in data["reading_rules"]:
        for i, ex in enumerate(r["examples"], 1):
            check_tr(f"{r['id']} ex{i}", ex["tr"])

    a1_count = sum(1 for w in data["words"] if w.get("level") == "A1")
    a2_count = sum(1 for w in data["words"] if w.get("level") == "A2")
    print(f"Lessons: {len(data['lessons'])}, Words: {len(data['words'])} (A1: {a1_count}, A2: {a2_count})")
    print(f"Reading rules: {len(data['reading_rules'])}, Grammar: {len(data['grammar'])}")
    print(f"Start days: {len(data['start_plan'])}, Dialogues: {len(data['dialogues'])}, Culture facts: {len(data['culture_facts'])}")
    print(f"Intentional duplicates: {intentional_seen}")
    print(f"UNEXPECTED duplicates: {unexpected_dups}")
    print(f"Latin letters in transcriptions: {latin_issues}")
    print(f"Audio paths checked: {len(all_audio_paths)}, missing/stale: {len(missing_audio)}")


if __name__ == "__main__":
    main()
