# -*- coding: utf-8 -*-
"""Merge Grammar (24 patterns, 48 examples) + A2 Lessons 13-24 (300 words) into data.json."""
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(Path(__file__).resolve().parent))

from build_dataset import decompose_hangul, clean_ru, end_punct
from grammar_data import GRAMMAR_GROUPS, GRAMMAR
from curriculum_a2_part1 import LESSONS_13_18
from curriculum_a2_part2 import LESSONS_19_24


def main():
    data = json.load(open(ROOT / "data.json", encoding="utf-8"))
    # Keep only base lessons 1-12 and words 1-300 so script is idempotent
    base_lessons = [l for l in data["lessons"] if l["num"] <= 12]
    base_words = [w for w in data["words"] if int(w["id"][1:]) <= 300]
    seen = {w["ko"]: w["l"] for w in base_words}

    new_lessons_raw = LESSONS_13_18 + LESSONS_19_24
    new_lessons_meta = []
    new_words = []
    wid = 301

    dups = []
    for l in new_lessons_raw:
        new_lessons_meta.append({
            "id": l["id"],
            "num": l["num"],
            "title": l["title"],
            "ko_title": l["ko_title"],
            "desc": l["desc"],
            "level": "A2",
            "count": len(l["words"]),
        })
        for row in l["words"]:
            if len(row) != 7:
                raise ValueError(f"Bad tuple in {l['id']}: {row}")
            ko, tr, ru, note, ex_ko, ex_tr, ex_ru = row
            if ko in seen:
                dups.append((ko, seen[ko], l["id"]))
            seen[ko] = l["id"]
            item_id = f"w{wid:03d}"
            new_words.append({
                "id": item_id,
                "l": l["id"],
                "level": "A2",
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

    # Add grammar audio paths
    grammar_with_audio = []
    for g in GRAMMAR:
        g_copy = dict(g)
        exs = []
        for idx, ex in enumerate(g["examples"], 1):
            e = dict(ex)
            e["audio"] = f"audio/ko/g_{g['id']}_{idx}.mp3"
            exs.append(e)
        g_copy["examples"] = exs
        grammar_with_audio.append(g_copy)

    # Update data.json
    data["grammar_groups"] = GRAMMAR_GROUPS
    data["grammar"] = grammar_with_audio
    data["lessons"] = base_lessons + new_lessons_meta
    data["words"] = base_words + new_words
    (ROOT / "data.json").write_text(json.dumps(data, ensure_ascii=False, indent=2), encoding="utf-8")

    # Build NEW audio scripts only (38 tracks: 2 grammar + 36 A2 lesson tracks)
    batches = []

    g_items_1, g_lines_1 = [], []
    g_items_2, g_lines_2 = [], []
    for i, g in enumerate(grammar_with_audio):
        for j, ex in enumerate(g["examples"], 1):
            item_name = f"g_{g['id']}_{j}"
            line = end_punct(ex["ko"])
            if i < 12:
                g_items_1.append(item_name)
                g_lines_1.append(line)
            else:
                g_items_2.append(item_name)
                g_lines_2.append(line)

    batches.append({
        "key": "grammar_ko_1", "lang": "ko", "kind": "grammar",
        "items": g_items_1, "prompt": " [long pause] ".join(g_lines_1),
    })
    batches.append({
        "key": "grammar_ko_2", "lang": "ko", "kind": "grammar",
        "items": g_items_2, "prompt": " [long pause] ".join(g_lines_2),
    })

    for l in new_lessons_meta:
        lid = l["id"]
        lw = [w for w in new_words if w["l"] == lid]
        batches.append({
            "key": f"{lid}_ko_words", "lang": "ko", "kind": "lesson_words", "lesson": lid,
            "items": [w["id"] for w in lw],
            "prompt": " [long pause] ".join([end_punct(w["ko"]) for w in lw]),
        })
        batches.append({
            "key": f"{lid}_ko_ex", "lang": "ko", "kind": "lesson_ex", "lesson": lid,
            "items": [w["id"] for w in lw],
            "prompt": " [long pause] ".join([end_punct(w["ex"]["ko"]) for w in lw]),
        })
        batches.append({
            "key": f"{lid}_ru_words", "lang": "ru", "kind": "lesson_ru", "lesson": lid,
            "items": [w["id"] for w in lw],
            "prompt": " [long pause] ".join([end_punct(clean_ru(w["ru"])) for w in lw]),
        })

    (ROOT / "scripts" / "audio_scripts_a2.json").write_text(
        json.dumps(batches, ensure_ascii=False, indent=2), encoding="utf-8"
    )

    total_chars = sum(len(b["prompt"]) for b in batches)
    print(f"Total lessons: {len(data['lessons'])}, Total words: {len(data['words'])}")
    print(f"Grammar patterns: {len(data['grammar'])}, Grammar examples: {sum(len(g['examples']) for g in data['grammar'])}")
    print(f"Duplicates found: {len(dups)} -> {dups}")
    print(f"New audio batches: {len(batches)}, chars: {total_chars:,}, est credits: ~{total_chars * 0.5:,.0f}")


if __name__ == "__main__":
    main()
