# AGENTS.md — hướng dẫn cho AI agent / session làm việc mới

> Đọc file này trước khi sửa bất cứ thứ gì. Mục tiêu: một session mới (Arena, Claude Code,
> Cursor, Codex…) mở repo này lên là **chạy được preview trong 2 phút** và không phá vỡ
> những ràng buộc đã chốt với chủ dự án.

---

## 1. Dự án là gì

Website portfolio tĩnh (tiếng Việt) của **Phan Thanh Tú** — 3D artist, Hà Nội.
HTML + CSS + JS thuần. **Không framework, không bundler, không `npm install`.**
Trang chủ tĩnh đọc dữ liệu dự án từ `data/projects.json` bằng `fetch`, nên **phải chạy qua web
server**, không mở bằng `file://`.

- Repo: https://github.com/chupentamhanh/Absolute_Website_Portfolio
- Site đang chạy: https://chupentamhanh.github.io/Absolute_Website_Portfolio/
- 15 trang · 12 dự án · 35 clip video · tổng repo ~53 MB

---

## 2. Chạy preview (việc đầu tiên cần làm)

```bash
git clone https://github.com/chupentamhanh/Absolute_Website_Portfolio.git
cd Absolute_Website_Portfolio
python3 -m http.server 8000 --bind 0.0.0.0
```

Rồi mở `http://localhost:8000`.

**Nếu chạy trong sandbox/container có cơ chế preview (như Arena):** phải bind `0.0.0.0`
(không phải `127.0.0.1`) và giữ process chạy nền, ví dụ
`python3 -m http.server 8000 --bind 0.0.0.0 --directory <repo>` chạy bằng tiến trình nền,
rồi mở qua URL preview của nền tảng. Trên Windows: `tools\preview.bat`.
Trên macOS/Linux: `./tools/preview.sh` (tự chọn cổng trống và in địa chỉ LAN).

Kiểm tra nhanh sau khi server lên: mở `index.html`, `projects.html`, và một trang dự án
(`du-an/jewelry-2022.html`) — phải thấy ảnh, video và **không có lỗi 404 trong console**.

---

## 3. Sửa nội dung — chỉ một nguồn sự thật

Toàn bộ chữ/ảnh/video của 12 dự án nằm trong **`data/projects.json`**. Không sửa tay
`du-an/*.html` (file sinh tự động, sẽ bị ghi đè).

```bash
# sau khi sửa JSON:
python3 tools/build-pages.py
```

Script này: sinh lại `du-an/*.html`, khối danh sách trong `projects.html`, spec sheet + dòng thời
gian trong `index.html`. Nó **chạy `check_copy()`** và sẽ **dừng build** nếu một dự án thiếu:
`summary` ≥ 60 ký tự, `intro` ≥ 100 ký tự, `body` ≥ 2 đoạn và mỗi đoạn ≥ 80 ký tự.
Đó là ràng buộc của chủ dự án: **mọi dự án phải có lời mở đầu + mô tả chi tiết**.

Phần chữ viết tay (sửa trực tiếp): `index.html`, `projects.html`, `cv.html`.
Các khối giữa `<!--SPEC:…-->`, `<!--TIMELINE:…-->`, `<!--GRID:…-->` là do script sinh — đừng sửa.

---

## 4. Ràng buộc nội dung (đã chốt với chủ dự án — không tự ý đổi)

- **Giọng văn:** tiếng Việt, ngôi "mình", đời thường, có chút tự trào, không sáo rỗng, không emoji.
  Riêng `cv.html` + PDF CV giữ giọng trang trọng (để nhà tuyển dụng đọc).
- **Mỗi ảnh chỉ xuất hiện một lần** trên toàn site; **không dùng media của dự án này cho dự án khác**.
- Ảnh bìa luôn nằm trên cùng trang dự án; media bên dưới mới là video/gallery.
- Không hiển thị số thứ tự kiểu `№ 06` trên ảnh bìa (đã bỏ theo yêu cầu).
- **CV PDF phải đúng 3 trang A4** — kiểm bằng `python3 tools/export-cv.py`.
- Dự án nào chưa có media thì để trống, **không lấy clip dự án khác lấp vào**.

---

## 5. Thêm / thay video — ngân sách dung lượng là ràng buộc cứng

Cả site phải giữ **< 50 MB** và **mỗi file < 10 MB** (ngưỡng Netlify Drop + để mobile tải nhanh).
Trước khi thêm clip, xem dung lượng hiện tại:

```bash
du -sh . ; find . -type f -printf "%s %p\n" | sort -rn | head -5
```

Nén bằng script có sẵn (tự chọn bitrate theo độ dài clip):

```bash
./tools/encode-web.sh <video-gốc> <thư-mục-dự-án> <tên-clip> [giây-lấy-poster]
# ví dụ: ./tools/encode-web.sh ~/Movies/FindMyself.mp4 audio-visualization find-myself 160
```

Kết quả: `assets/video/<dự án>/<clip>.mp4` (960 px rộng, 24 fps) + poster
`assets/img/work/<dự án>/<clip>-poster.jpg`. Sau đó thêm một mục vào mảng `videos` của dự án
trong `data/projects.json` rồi chạy `build-pages.py`.

Nếu tổng vượt 50 MB: siết các clip dài nhất (`tools/shrink-long.py`) hoặc nén lại toàn bộ
(`tools/rencode-all.py`, cần biến `VIDEO_MASTER` trỏ tới thư mục bản gốc). **Không cắt bớt giây**
của clip — chủ dự án muốn giữ nguyên thời lượng.

---

## 6. Kiểm tra trước khi push

```bash
pip install playwright && playwright install chromium   # lần đầu
python3 tools/qa_sweep.py
```

Yêu cầu: `404/requestfail: 0`, `overflow: 0`, `js errors: 0` trên 15 trang × 3 khổ
(1440 / 1024 / 390). Với video, nhớ kiểm cả **phát được thật** (không chỉ có thẻ `<video>`):
cuộn tới, chờ `currentSrc` khác rỗng rồi mới `play()` — video trên site dùng `preload="none"`
và chỉ gán `src` khi vào khung nhìn; gọi `play()` sớm sẽ treo promise.

---

## 7. Deploy

**Cách chính:** `git push` lên `main` → GitHub Pages tự build (khoảng 1 phút).
URL: https://chupentamhanh.github.io/Absolute_Website_Portfolio/

**Cách phụ:** Netlify Drop — tạo bản gọn rồi kéo thả:

```bash
mkdir -p site-deploy
tar -cf - --exclude=assets/models --exclude=vendor --exclude=tools . | tar -xf - -C site-deploy
```

Sau khi push, nhớ sửa `V = "NN"` trong `tools/build-pages.py` và `?v=NN` trong `index.html`,
`projects.html`, `cv.html` (cache-bust cho CSS/JS khi có thay đổi giao diện).

---

## 8. Bản đồ file

| Đường dẫn | Vai trò |
|---|---|
| `data/projects.json` | **nguồn dữ liệu chính** của 12 dự án (chữ, ảnh, video) |
| `tools/build-pages.py` | sinh `du-an/*.html` + danh sách + spec/timeline; có `check_copy()` |
| `tools/export-cv.py` | xuất `cv-phan-thanh-tu.pdf` (3 trang) |
| `tools/encode-web.sh` | nén 1 video mới + poster |
| `tools/qa_sweep.py` | quét 404 / tràn ngang / lỗi JS |
| `tools/make-covers.py`, `make-brass-assets.py` | sinh ảnh bìa và SVG đồng (chỉ chạy khi cần) |
| `styles.css` | toàn bộ CSS, có "brass system" (đồng) + responsive |
| `app.js` | menu, lightbox, lọc dự án, lazy-load video |
| `HUONG-DAN.md` | nhật ký 30 vòng làm việc + mọi quyết định — **đọc khi cần hiểu "vì sao"** |

---

## 9. Không được làm

- Không `npm`/`pip` thêm thư viện runtime vào site — phải giữ 100% tĩnh, chạy offline.
- Không commit thư mục bản gốc video (`_video-master/`), `shots/`, `site-deploy/`, file `ffmpeg`
  (`.gitignore` đã chặn).
- Không bật Git LFS: file lớn nhất hiện tại 7,9 MB, vẫn dưới ngưỡng GitHub.
- Không force-push đè lịch sử của chủ repo.
