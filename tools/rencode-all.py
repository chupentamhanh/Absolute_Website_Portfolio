#!/usr/bin/env python3
"""Nén lại TOÀN BỘ video của site cho bản web nhẹ (Netlify Drop an toàn:
tổng < 50 MB, mỗi file < 10 MB).

Cách dùng:
    python3 tools/rencode-all.py
Bản trước khi nén được chuyển sang thư mục VIDEO_MASTER (mặc định ./_video-master)
để có thể lấy lại. Cần ffmpeg trong PATH, hoặc đặt biến môi trường FFMPEG."""
import json, os, re, shutil, subprocess, sys

FF = os.environ.get("FFMPEG", "ffmpeg")   # đặt biến môi trường FFMPEG nếu ffmpeg không có trong PATH
SITE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
MASTER = os.environ.get("VIDEO_MASTER", "/path/to/_video-master")
BIG_AUDIO = {"mic-gramophone", "jewelry-original"}   # có lời / nhạc: giữ audio tốt hơn

def probe(path):
    out = subprocess.run([FF, "-i", path], capture_output=True, text=True).stderr
    d = re.search(r"Duration: (\d+):(\d+):([\d.]+)", out)
    dur = int(d.group(1))*3600 + int(d.group(2))*60 + float(d.group(3)) if d else 0
    v = re.search(r"Stream #0:0.*?, (\d+)x(\d+)", out)
    w, h = (int(v.group(1)), int(v.group(2))) if v else (1920, 1080)
    has_audio = bool(re.search(r"Stream #0:1.*Audio:", out))
    return dur, w, h, has_audio

def vbit(dur):
    if dur <= 30:  return "430k", "580k"
    if dur <= 75:  return "300k", "420k"
    return "220k", "320k"

def vf(w, h):
    if h > w:                      # dọc: 9:16 → 540x960, 4:5 → 768x960
        return "scale=-2:960:flags=lanczos"
    return "scale=960:-2:flags=lanczos"

files = sorted(subprocess.run(["find", f"{SITE}/assets/video", "-name", "*.mp4"],
               capture_output=True, text=True).stdout.split())
report = []
for f in files:
    rel = os.path.relpath(f, SITE)
    dur, w, h, au = probe(f)
    b, mx = vbit(dur)
    abr = "48k" if os.path.basename(f) in BIG_AUDIO or "mic-gramophone" in rel else "40k"
    mpath = os.path.join(MASTER, rel)
    os.makedirs(os.path.dirname(mpath), exist_ok=True)
    if not os.path.exists(mpath):
        shutil.move(f, mpath)
    cmd = [FF, "-y", "-v", "error", "-i", mpath,
           "-vf", f"{vf(w,h)},fps=24,setsar=1",
           "-c:v", "libx264", "-profile:v", "high", "-b:v", b, "-maxrate", mx,
           "-bufsize", "2M", "-preset", "veryfast", "-pix_fmt", "yuv420p"]
    cmd += (["-c:a", "aac", "-b:a", abr, "-ac", "1"] if au else ["-an"])
    cmd += ["-movflags", "+faststart", f]
    subprocess.run(cmd, check=True)
    sz = os.path.getsize(f)
    report.append({"file": rel, "dur": round(dur,1), "src_mb": round(os.path.getsize(mpath)/1e6,2),
                   "new_mb": round(sz/1e6,2), "kbps": b, "audio": au})
    print(f"{rel:58} {dur:6.1f}s {os.path.getsize(mpath)/1e6:7.2f} → {sz/1e6:5.2f} MB", flush=True)

json.dump(report, open("rencode-report.json", "w"), indent=1)
print("XONG", len(report), "clip, tổng mới:", round(sum(r["new_mb"] for r in report),1), "MB")
