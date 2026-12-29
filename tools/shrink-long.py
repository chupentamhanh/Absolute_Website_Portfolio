#!/usr/bin/env python3
"""Siết lại các clip dài nhất của site (dùng khi cần giảm tổng dung lượng).

Xuất lại từ BẢN GỐC (không nén chồng lên bản đã nén) để giữ chất lượng.

Cách dùng:
    python3 tools/shrink-long.py
    VIDEO_MASTER=~/Drive/_video-master python3 tools/shrink-long.py

VIDEO_MASTER là thư mục chứa bản gốc, giữ đúng cấu trúc assets/video/... (không nằm trong repo).
Cần ffmpeg trong PATH, hoặc đặt biến môi trường FFMPEG.
"""
import os
import re
import subprocess

FF = os.environ.get("FFMPEG", "ffmpeg")
SITE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
MASTER = os.environ.get("VIDEO_MASTER", os.path.join(os.path.dirname(SITE), "_video-master"))

# (đường dẫn tương đối trong site, bitrate tiếng)
JOBS = [
    ("assets/video/mystery-shack/shack-original.mp4", "40k"),
    ("assets/video/mic-gramophone/little-adventures.mp4", "48k"),
    ("assets/video/atmospheric-environments/study-room.mp4", "40k"),
    ("assets/video/atmospheric-environments/night-city.mp4", "40k"),
    ("assets/video/atmospheric-environments/corner-restaurant.mp4", "40k"),
]

for rel, abr in JOBS:
    src = os.path.join(MASTER, rel)
    dst = os.path.join(SITE, rel)
    if not os.path.exists(src):
        print(f"bỏ qua (không thấy bản gốc): {rel}")
        continue
    out = subprocess.run([FF, "-i", src], capture_output=True, text=True).stderr
    m = re.search(r"Video: .*?, (\d+)x(\d+)", out)
    w, h = int(m.group(1)), int(m.group(2))
    vf = ("scale=-2:960:flags=lanczos" if h > w else "scale=960:-2:flags=lanczos") + ",fps=24,setsar=1"
    before = os.path.getsize(dst)
    subprocess.run([
        FF, "-y", "-v", "error", "-i", src, "-vf", vf,
        "-c:v", "libx264", "-profile:v", "high", "-b:v", "170k", "-maxrate", "250k",
        "-bufsize", "2M", "-preset", "veryfast", "-pix_fmt", "yuv420p",
        "-c:a", "aac", "-b:a", abr, "-ac", "1", "-movflags", "+faststart", dst,
    ], check=True)
    print(f"{rel:58} {before/1e6:5.2f} → {os.path.getsize(dst)/1e6:5.2f} MB", flush=True)

print("XONG")
