# -*- coding: utf-8 -*-
"""Split all downloaded batch MP3s into per-item clips and report status."""
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(Path(__file__).resolve().parent))
from split_audio import split_mp3

RAW = ROOT / "audio" / "raw"
KO = ROOT / "audio" / "ko"
RU = ROOT / "audio" / "ru"


def output_names_for_batch(b):
    kind = b["kind"]
    if kind == "hangul":
        out = KO if b["lang"] == "ko" else RU
        return out, [f"h_{x}" for x in b["items"]]
    if kind == "batchim":
        return KO, [f"b_{x}" for x in b["items"]]
    if kind == "rules":
        return KO, [f"r_{x}" for x in b["items"]]
    if kind == "lesson_words":
        return KO, [f"{b['lesson']}_w_{x}" for x in b["items"]]
    if kind == "lesson_ex":
        return KO, [f"{b['lesson']}_e_{x}" for x in b["items"]]
    if kind == "lesson_ru":
        return RU, [f"{b['lesson']}_w_{x}" for x in b["items"]]
    raise ValueError(f"Unknown kind: {kind}")


def main():
    batches = json.load(open(ROOT / "scripts" / "audio_scripts.json", encoding="utf-8"))
    ok_list, warn_list, missing_list = [], [], []
    for b in batches:
        key = b["key"]
        raw_mp3 = RAW / f"{key}.mp3"
        if not raw_mp3.exists() or raw_mp3.stat().st_size < 1000:
            missing_list.append(key)
            continue
        out_dir, names = output_names_for_batch(b)
        ok, found = split_mp3(raw_mp3, out_dir, names)
        if ok:
            ok_list.append((key, found))
        else:
            warn_list.append((key, found, len(names)))

    print("\n=== SUMMARY ===")
    print(f"OK: {len(ok_list)} batches ({sum(c for _, c in ok_list)} clips)")
    if warn_list:
        print(f"WARN (count mismatch): {len(warn_list)}")
        for k, f, e in warn_list:
            print(f"  - {k}: {f}/{e}")
    if missing_list:
        print(f"MISSING raw: {missing_list}")


if __name__ == "__main__":
    main()
