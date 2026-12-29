#!/bin/bash
# Nén một video bất kỳ thành bản web nhẹ cho site + tạo poster.
#
# Cách dùng:
#   ./tools/encode-web.sh <video-gốc> <thư-mục-dự-án> <tên-clip> [giây-lấy-poster]
#
# Ví dụ:
#   ./tools/encode-web.sh ~/Movies/FindMyself_Done.mp4 audio-visualization find-myself 160
#   ./tools/encode-web.sh ~/Movies/Rain_Forest.mp4 atmospheric-environments rain-forest 2
#
# Kết quả:
#   assets/video/<thư-mục>/<tên-clip>.mp4         (960 rộng / 960 cao nếu clip dọc, 24 fps)
#   assets/img/work/<thư-mục>/<tên-clip>-poster.jpg
#
# Bitrate tự chọn theo độ dài (giống toàn bộ clip đang có trên site):
#   ≤ 30 s → 430k · 30–75 s → 300k · > 75 s → 220k
# Cần ffmpeg trong PATH, hoặc đặt biến môi trường FFMPEG.
set -e

SRC="$1"; DIR="$2"; SLUG="$3"; POSTER_T="${4:-3}"
if [ -z "$SRC" ] || [ -z "$DIR" ] || [ -z "$SLUG" ]; then
  echo "Dùng: $0 <video-gốc> <thư-mục-dự-án> <tên-clip> [giây-lấy-poster]"; exit 1
fi

FF="${FFMPEG:-ffmpeg}"
ROOT="$(cd "$(dirname "$0")/.." && pwd)"
OUT="$ROOT/assets/video/$DIR"
POS="$ROOT/assets/img/work/$DIR"
mkdir -p "$OUT" "$POS"

DUR=$($FF -i "$SRC" 2>&1 | grep -o 'Duration: [0-9:.]*' | head -1 | cut -d' ' -f2)
SECS=$(echo "$DUR" | awk -F: '{print ($1*3600)+($2*60)+$3}')
HW=$($FF -i "$SRC" 2>&1 | grep -o '[0-9]\{2,5\}x[0-9]\{2,5\}' | head -1)
W=${HW%x*}; H=${HW#*x}

if [ "$SECS" -le 30 ] 2>/dev/null; then B=430k; MX=580k
elif [ "$SECS" -le 75 ] 2>/dev/null; then B=300k; MX=420k
else B=220k; MX=320k; fi

if [ "$H" -gt "$W" ] 2>/dev/null; then SCALE="scale=-2:960:flags=lanczos"
else SCALE="scale=960:-2:flags=lanczos"; fi

echo "→ $SLUG: ${DUR} · ${W}x${H} · bitrate $B"
$FF -y -v error -i "$SRC" -vf "$SCALE,fps=24,setsar=1" \
  -c:v libx264 -profile:v high -b:v "$B" -maxrate "$MX" -bufsize 2M -preset veryfast \
  -pix_fmt yuv420p -c:a aac -b:a 40k -ac 1 -movflags +faststart "$OUT/$SLUG.mp4"

$FF -y -v error -ss "$POSTER_T" -i "$OUT/$SLUG.mp4" -frames:v 1 \
  -vf "scale=720:-2,setsar=1" -q:v 4 "$POS/$SLUG-poster.jpg"

echo "   video : $(du -h "$OUT/$SLUG.mp4" | cut -f1)  → $OUT/$SLUG.mp4"
echo "   poster: $(du -h "$POS/$SLUG-poster.jpg" | cut -f1)  → $POS/$SLUG-poster.jpg"
echo "   Nhớ thêm một mục vào mảng \"videos\" của dự án trong data/projects.json rồi chạy: python3 tools/build-pages.py"
