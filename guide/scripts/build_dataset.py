# -*- coding: utf-8 -*-
"""Build validated curriculum JSON and audio generation scripts."""
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(Path(__file__).resolve().parent))

from curriculum_part1 import HANGUL_GROUPS, HANGUL, BATCHIM_GROUPS, DOUBLE_BATCHIM, READING_RULES
from curriculum_part2 import LESSONS_1_6
from curriculum_part3 import LESSONS_7_12

# Unicode Hangul decomposition
CHOSUNG = list("ㄱㄲㄴㄷㄸㄹㅁㅂㅃㅅㅆㅇㅈㅉㅊㅋㅌㅍㅎ")
JUNGSUNG = list("ㅏㅐㅑㅒㅓㅔㅕㅖㅗㅘㅙㅚㅛㅜㅝㅞㅟㅠㅡㅢㅣ")
JONGSUNG = [""] + list("ㄱㄲㄳㄴㄵㄶㄷㄹㄺㄻㄼㄽㄾㄿㅀㅁㅂㅄㅅㅆㅇㅈㅊㅋㅌㅍㅎ")


def decompose_hangul(text: str) -> str:
    parts = []
    for ch in text:
        code = ord(ch)
        if 0xAC00 <= code <= 0xD7A3:
            s_idx = code - 0xAC00
            cho = CHOSUNG[s_idx // 588]
            jung = JUNGSUNG[(s_idx % 588) // 28]
            jong = JONGSUNG[s_idx % 28]
            parts.append(f"{cho}+{jung}" + (f"+{jong}" if jong else ""))
        elif ch == " ":
            parts.append("/")
    return " · ".join(parts)


def clean_ru(s: str) -> str:
    s = s.replace(" / ", ", ").replace("/", ", ").replace("; ", ", ")
    s = s.replace("(", ", ").replace(")", "")
    s = s.replace(" ,", ",").replace("  ", " ").strip(" ,.")
    return s


def end_punct(s: str) -> str:
    s = s.strip()
    if s.endswith(("?", "!", ".")):
        return s
    return s + "."


def main():
    lessons_raw = LESSONS_1_6 + LESSONS_7_12
    lessons_meta = []
    words = []
    seen = {}
    wid = 1

    for l in lessons_raw:
        lessons_meta.append({
            "id": l["id"],
            "num": l["num"],
            "title": l["title"],
            "ko_title": l["ko_title"],
            "desc": l["desc"],
            "count": len(l["words"]),
        })
        for ko, tr, ru, note, ex_ko, ex_tr, ex_ru in l["words"]:
            if ko in seen:
                print(f"DUPLICATE WARNING: {ko} in {seen[ko]} and {l['id']}")
            seen[ko] = l["id"]
            item_id = f"w{wid:03d}"
            words.append({
                "id": item_id,
                "l": l["id"],
                "ko": ko,
                "tr": tr,
                "ru": ru,
                "j": decompose_hangul(ko),
                "note": note,
                "ex": {
                    "ko": ex_ko,
                    "tr": ex_tr,
                    "ru": ex_ru,
                },
                "audio": {
                    "ko_word": f"audio/ko/{l['id']}_w_{item_id}.mp3",
                    "ko_ex": f"audio/ko/{l['id']}_e_{item_id}.mp3",
                    "ru_word": f"audio/ru/{l['id']}_w_{item_id}.mp3",
                },
            })
            wid += 1

    data = {
        "hangul_groups": HANGUL_GROUPS,
        "hangul": HANGUL,
        "batchim_groups": BATCHIM_GROUPS,
        "double_batchim": DOUBLE_BATCHIM,
        "reading_rules": READING_RULES,
        "lessons": lessons_meta,
        "words": words,
    }

    # Build batch audio scripts (one track per section/lesson with clear [pause] markers)
    # Using eleven_v4 [long pause] gives reliable ~1.2-1.8s silence for ffmpeg splitting.
    audio_batches = []

    # 1. Hangul KO (name + example word)
    ko_h_lines = [f"{h['name']}! [short pause] {end_punct(h['ex'])}" for h in HANGUL]
    audio_batches.append({
        "key": "hangul_ko",
        "lang": "ko",
        "kind": "hangul",
        "items": [h["id"] for h in HANGUL],
        "prompt": " [long pause] ".join(ko_h_lines),
    })

    # 2. Hangul RU (letter name + sound + example translation)
    ru_h_lines = [f"{clean_ru(h['name_ru'])}. Звук: {clean_ru(h['sound'].strip('[]'))}. Пример: {clean_ru(h['ex_ru'])}." for h in HANGUL]
    audio_batches.append({
        "key": "hangul_ru",
        "lang": "ru",
        "kind": "hangul",
        "items": [h["id"] for h in HANGUL],
        "prompt": " [long pause] ".join(ru_h_lines),
    })

    # 3. Batchim KO (7 groups + 11 double + 5 rules examples)
    b_items = []
    b_lines = []
    for bg in BATCHIM_GROUPS:
        b_items.append(bg["id"])
        b_lines.append(end_punct(bg["ex"]))
    for i, db in enumerate(DOUBLE_BATCHIM, 1):
        b_items.append(f"db{i:02d}")
        b_lines.append(f"{db['ex']}! [short pause] {end_punct(db['link'].split('[')[0].strip())}")
    audio_batches.append({
        "key": "batchim_ko",
        "lang": "ko",
        "kind": "batchim",
        "items": b_items,
        "prompt": " [long pause] ".join(b_lines),
    })

    # 4. Reading rules KO
    r_items = []
    r_lines = []
    for rr in READING_RULES:
        for j, ex in enumerate(rr["examples"], 1):
            r_items.append(f"{rr['id']}_{j}")
            r_lines.append(end_punct(ex["ko"]))
    audio_batches.append({
        "key": "rules_ko",
        "lang": "ko",
        "kind": "rules",
        "items": r_items,
        "prompt": " [long pause] ".join(r_lines),
    })

    # 5. Per-lesson KO words, KO examples, RU meanings (each lesson = 1 clean track, also playable as podcast!)
    for l in lessons_meta:
        lid = l["id"]
        lw = [w for w in words if w["l"] == lid]
        # KO words
        audio_batches.append({
            "key": f"{lid}_ko_words",
            "lang": "ko",
            "kind": "lesson_words",
            "lesson": lid,
            "items": [w["id"] for w in lw],
            "prompt": " [long pause] ".join([end_punct(w["ko"]) for w in lw]),
        })
        # KO examples
        audio_batches.append({
            "key": f"{lid}_ko_ex",
            "lang": "ko",
            "kind": "lesson_ex",
            "lesson": lid,
            "items": [w["id"] for w in lw],
            "prompt": " [long pause] ".join([end_punct(w["ex"]["ko"]) for w in lw]),
        })
        # RU meanings
        audio_batches.append({
            "key": f"{lid}_ru_words",
            "lang": "ru",
            "kind": "lesson_ru",
            "lesson": lid,
            "items": [w["id"] for w in lw],
            "prompt": " [long pause] ".join([end_punct(clean_ru(w["ru"])) for w in lw]),
        })

    # Write outputs
    (ROOT / "data.json").write_text(json.dumps(data, ensure_ascii=False, indent=2), encoding="utf-8")
    (ROOT / "scripts" / "audio_scripts.json").write_text(json.dumps(audio_batches, ensure_ascii=False, indent=2), encoding="utf-8")

    # Summary stats
    total_chars = sum(len(b["prompt"]) for b in audio_batches)
    ko_chars = sum(len(b["prompt"]) for b in audio_batches if b["lang"] == "ko")
    ru_chars = sum(len(b["prompt"]) for b in audio_batches if b["lang"] == "ru")
    print(f"Hangul letters: {len(HANGUL)}")
    print(f"Batchim groups: {len(BATCHIM_GROUPS)}, Double: {len(DOUBLE_BATCHIM)}, Rules: {len(READING_RULES)}")
    print(f"Lessons: {len(lessons_meta)}, Words: {len(words)}")
    print(f"Audio batches: {len(audio_batches)}")
    print(f"Total chars (with [pause] tags): {total_chars:,} (KO: {ko_chars:,}, RU: {ru_chars:,})")
    print(f"Estimated credits at ~0.5 cr/char (50% MCP discount): ~{total_chars * 0.5:,.0f}")
    # Also without tags estimate
    no_tag_chars = sum(len(b["prompt"].replace(" [long pause] ", " ").replace(" [short pause] ", " ")) for b in audio_batches)
    print(f"Chars without tags: {no_tag_chars:,} (~{no_tag_chars * 0.5:,.0f} credits)")


if __name__ == "__main__":
    main()
