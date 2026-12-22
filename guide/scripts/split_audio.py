# -*- coding: utf-8 -*-
"""Split a batch MP3 on silence into exact per-item MP3 clips using ffmpeg."""
import re
import subprocess
import sys
from pathlib import Path


def detect_silences(mp3_path: Path, noise_db: str = "-35dB", min_dur: float = 0.55):
    cmd = [
        "ffmpeg", "-hide_banner", "-i", str(mp3_path),
        "-af", f"silencedetect=noise={noise_db}:d={min_dur}",
        "-f", "null", "-"
    ]
    res = subprocess.run(cmd, stderr=subprocess.PIPE, stdout=subprocess.PIPE, text=True)
    starts = [float(x) for x in re.findall(r"silence_start: ([0-9.]+)", res.stderr)]
    ends = [float(x) for x in re.findall(r"silence_end: ([0-9.]+)", res.stderr)]
    dur_m = re.search(r"Duration: (\d+):(\d+):([0-9.]+)", res.stderr)
    total_dur = 0.0
    if dur_m:
        h, m, s = dur_m.groups()
        total_dur = int(h) * 3600 + int(m) * 60 + float(s)
    return starts, ends, total_dur


def get_segments(starts, ends, total_dur):
    segs = []
    cur = 0.0
    for i, s in enumerate(starts):
        e = ends[i] if i < len(ends) else total_dur
        if s - cur > 0.12:
            segs.append((max(0.0, cur - 0.05), min(total_dur, s + 0.08)))
        cur = e
    if total_dur - cur > 0.15:
        segs.append((max(0.0, cur - 0.05), total_dur))
    return segs


def find_best_split(mp3_path: Path, expected_count: int):
    # Try different silence thresholds to hit exact expected_count cleanly
    for min_dur in [0.9, 0.8, 0.7, 0.65, 0.6, 0.55, 0.5, 0.45, 0.4, 1.0, 1.1, 1.2, 1.35, 1.5]:
        for noise in ["-35dB", "-30dB", "-40dB", "-28dB"]:
            starts, ends, total_dur = detect_silences(mp3_path, noise_db=noise, min_dur=min_dur)
            segs = get_segments(starts, ends, total_dur)
            if len(segs) == expected_count:
                return segs, noise, min_dur, total_dur
    # Fallback: pick closest count
    best = None
    for min_dur in [0.5, 0.6, 0.7, 0.8, 0.9, 1.0]:
        starts, ends, total_dur = detect_silences(mp3_path, noise_db="-35dB", min_dur=min_dur)
        segs = get_segments(starts, ends, total_dur)
        diff = abs(len(segs) - expected_count)
        if best is None or diff < best[0]:
            best = (diff, segs, "-35dB", min_dur, total_dur)
    return best[1], best[2], best[3], best[4]


def split_mp3(mp3_path: Path, out_dir: Path, names: list[str]):
    out_dir.mkdir(parents=True, exist_ok=True)
    segs, noise, min_dur, total_dur = find_best_split(mp3_path, len(names))
    ok = len(segs) == len(names)
    print(f"[{'OK' if ok else 'WARN'}] {mp3_path.name}: found {len(segs)}/{len(names)} segs (dur={total_dur:.2f}s, noise={noise}, min_dur={min_dur})")
    if not ok:
        return False, len(segs)
    for (st, en), name in zip(segs, names):
        out_file = out_dir / f"{name}.mp3"
        cmd = [
            "ffmpeg", "-y", "-hide_banner", "-loglevel", "error",
            "-ss", f"{st:.3f}", "-to", f"{en:.3f}",
            "-i", str(mp3_path),
            "-codec:a", "libmp3lame", "-b:a", "64k",
            str(out_file)
        ]
        subprocess.run(cmd, check=True)
    return True, len(segs)


if __name__ == "__main__":
    mp3 = Path(sys.argv[1])
    out_dir = Path(sys.argv[2])
    names = sys.argv[3].split(",")
    ok, found = split_mp3(mp3, out_dir, names)
    sys.exit(0 if ok else 2)
