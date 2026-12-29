#!/usr/bin/env python3
"""Nén video trang sức cho web: giữ nguyên độ dài, 1080 rộng, CRF 26, kèm poster.
Xuất metadata vào /home/user/tmp/jewelry-meta.json (gộp dần) để build vào projects.json.
"""
import os
import json, os, re, subprocess, sys

FF = os.environ.get("FFMPEG", "ffmpeg")   # đặt biến môi trường FFMPEG nếu ffmpeg không có trong PATH
SRC_DIR = "/home/user/google_drive"
OUT_DIR = "/home/user/site/assets/video/jewelry"
POSTER_DIR = "/home/user/site/assets/img/work/jewelry"
META = "/home/user/tmp/jewelry-meta.json"

os.makedirs(OUT_DIR, exist_ok=True)
os.makedirs(POSTER_DIR, exist_ok=True)


def probe(path):
    p = subprocess.run([FF, "-i", path], capture_output=True, text=True)
    txt = p.stderr
    dur = re.search(r"Duration: (\d+):(\d+):(\d+\.\d+)", txt)
    seconds = int(dur.group(1)) * 3600 + int(dur.group(2)) * 60 + float(dur.group(3)) if dur else 0
    m = re.search(r"Stream #0:0.*?(\d{2,4})x(\d{2,4})", txt, re.S)
    w, h = (int(m.group(1)), int(m.group(2))) if m else (0, 0)
    sar = re.search(r"\[SAR (\d+):(\d+) DAR (\d+):(\d+)\]", txt)
    if sar:
        dw = w * int(sar.group(1)) / int(sar.group(2))
        dh = h
    else:
        dw, dh = w, h
    has_audio = "Audio:" in txt
    from math import gcd
    g = gcd(round(dw), round(dh)) or 1
    ratio = f"{round(dw)//g}/{round(dh)//g}"
    # đưa về tỉ lệ quen thuộc
    for a, b in [(4, 5), (16, 9), (1, 1), (9, 16), (3, 4), (2, 3), (5, 4), (4, 3), (3, 2)]:
        if abs(dw / dh - a / b) < 0.02:
            ratio = f"{a}/{b}"
            break
    return seconds, round(dw), round(dh), ratio, has_audio


def encode(src_name, slug):
    src = os.path.join(SRC_DIR, src_name)
    dst = os.path.join(OUT_DIR, slug + ".mp4")
    poster = os.path.join(POSTER_DIR, slug + "-poster.jpg")
    seconds, dw, dh, ratio, has_audio = probe(src)
    target_w = min(1080, dw)
    subprocess.run(
        [FF, "-y", "-v", "error", "-i", src,
         "-vf", f"scale={target_w}:-2:flags=lanczos,setsar=1",
         "-c:v", "libx264", "-profile:v", "high", "-crf", "26", "-preset", "veryfast",
         "-pix_fmt", "yuv420p", "-movflags", "+faststart"] + (["-c:a", "aac", "-b:a", "96k"] if has_audio else ["-an"]) + [dst],
        check=True)
    subprocess.run([FF, "-y", "-v", "error", "-ss", "1.0", "-i", dst, "-frames:v", "1",
                    "-vf", f"scale={min(720, target_w)}:-2,setsar=1", "-q:v", "4", poster], check=True)
    return {
        "slug": slug,
        "src": f"assets/video/jewelry/{slug}.mp4",
        "poster": f"assets/img/work/jewelry/{slug}-poster.jpg",
        "ratio": ratio,
        "seconds": round(seconds, 2),
        "bytes": os.path.getsize(dst),
        "audio": has_audio,
    }


def main():
    pairs = [a.split("=") for a in sys.argv[1:]]
    meta = json.load(open(META, encoding="utf-8")) if os.path.exists(META) else []
    done = {m["slug"] for m in meta}
    for src_name, slug in pairs:
        if slug in done:
            print("bỏ qua", slug)
            continue
        info = encode(src_name, slug)
        meta.append(info)
        mm, ss = divmod(int(info["seconds"]), 60)
        print(f'{slug:24} {mm}:{ss:02d}  {info["bytes"]/1e6:5.2f} MB  {info["ratio"]:5}  audio={info["audio"]}')
    os.makedirs(os.path.dirname(META), exist_ok=True)
    json.dump(meta, open(META, "w", encoding="utf-8"), ensure_ascii=False, indent=2)
    print(f"tổng {len(meta)} clip, {sum(m['bytes'] for m in meta)/1e6:.1f} MB")


if __name__ == "__main__":
    main()
