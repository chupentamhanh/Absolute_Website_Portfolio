#!/bin/bash
# Chạy preview local cho site. Không cần cài gì ngoài python3.
#   ./tools/preview.sh          → cổng 8000
#   ./tools/preview.sh 8080     → cổng 8080
# Mở http://localhost:<cổng> trên máy này. Máy khác trong cùng wifi dùng IP LAN in ra bên dưới.
set -e
PORT="${1:-8000}"
ROOT="$(cd "$(dirname "$0")/.." && pwd)"
cd "$ROOT"

IP=""
if command -v ipconfig >/dev/null 2>&1; then IP=$(ipconfig getifaddr en0 2>/dev/null || true); fi
if [ -z "$IP" ] && command -v hostname >/dev/null 2>&1; then
  IP=$(hostname -I 2>/dev/null | awk '{print $1}')
fi

echo "→ Đang phục vụ: $ROOT"
echo "  Máy này   : http://localhost:$PORT"
[ -n "$IP" ] && echo "  Điện thoại: http://$IP:$PORT   (cùng wifi)"
echo "  Ctrl + C để dừng."
echo
exec python3 -m http.server "$PORT" --bind 0.0.0.0
