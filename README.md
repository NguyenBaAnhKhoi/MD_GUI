# 🗂️ MD_GUI — MarkItDown Studio

> Giao diện đồ họa (GUI) tiện lợi để chuyển đổi tài liệu sang Markdown, xây dựng trên thư viện [MarkItDown](https://github.com/microsoft/markitdown) của Microsoft.

[![Python](https://img.shields.io/badge/Python-3.9%2B-blue?logo=python)](https://www.python.org/)
[![Platform](https://img.shields.io/badge/Platform-Windows%20%7C%20Linux%20%7C%20macOS-lightgrey)](https://github.com/NguyenBaAnhKhoi/MD_GUI)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](./LICENSE)
[![GitHub](https://img.shields.io/badge/GitHub-NguyenBaAnhKhoi-black?logo=github)](https://github.com/NguyenBaAnhKhoi/MD_GUI)

---

## 📋 Mục lục

- [Giới thiệu](#-giới-thiệu)
- [Tính năng](#-tính-năng)
- [Định dạng hỗ trợ](#-định-dạng-hỗ-trợ)
- [Yêu cầu hệ thống](#-yêu-cầu-hệ-thống)
- [Cài đặt thư viện](#-cài-đặt-thư-viện)
- [Cách sử dụng](#-cách-sử-dụng)
- [Cách hoạt động](#-cách-hoạt-động)
- [Phân tích thuật toán chuyên sâu](#-phân-tích-thuật-toán-chuyên-sâu)
- [Xử lý tình huống lỗi thường gặp](#-xử-lý-tình-huống-lỗi-thường-gặp)
- [Cấu trúc thư mục](#-cấu-trúc-thư-mục)
- [Giấy phép](#-giấy-phép)

---

## 🌟 Giới thiệu

**MD_GUI** là một ứng dụng desktop giao diện đồ họa (Tkinter) giúp bạn **chuyển đổi các loại tài liệu phổ biến sang định dạng Markdown** một cách nhanh chóng mà không cần dùng dòng lệnh.

Dự án này phù hợp để:
- Chuẩn bị tài liệu cho các mô hình ngôn ngữ lớn (LLM / AI)
- Chuyển đổi hàng loạt file tài liệu sang Markdown
- Xem trước kết quả trực tiếp trong giao diện trước khi lưu

---

## ✨ Tính năng

| Tính năng | Mô tả |
|---|---|
| 📂 Kéo-thả / Duyệt file | Chọn file qua hộp thoại hoặc nhập đường dẫn |
| 👁️ Xem trước Markdown | Xem kết quả ngay trong cửa sổ trước khi lưu |
| 💾 Lưu file | Lưu kết quả ra file `.md` |
| 📋 Sao chép | Copy toàn bộ nội dung Markdown vào clipboard |
| 🌙 Giao diện tối (Dark Theme) | Thiết kế theo phong cách Catppuccin Mocha |
| 🔄 Chuyển đổi nền | Xử lý tách biệt (thread riêng), không treo giao diện |
| 📁 Chọn thư mục xuất | Tùy chọn thư mục lưu kết quả mặc định |

---

## 📄 Định dạng hỗ trợ

| Loại file | Phần mở rộng |
|---|---|
| PDF | `.pdf` |
| Word | `.docx` |
| PowerPoint | `.pptx` |
| Excel | `.xlsx`, `.xls` |
| Hình ảnh | `.jpg`, `.jpeg`, `.png`, `.gif`, `.webp` |
| HTML | `.html`, `.htm` |
| CSV / JSON / XML | `.csv`, `.json`, `.xml` |
| Văn bản thuần | `.txt`, `.md` |
| EPub | `.epub` |
| File nén | `.zip` |

> **Ghi chú:** Một số định dạng yêu cầu cài thêm thư viện tùy chọn (xem phần [Cài đặt thư viện](#-cài-đặt-thư-viện)).

---

## ⚙️ Yêu cầu hệ thống

- **Python:** 3.9 hoặc cao hơn (khuyến nghị 3.10+)
- **Hệ điều hành:** Windows 10/11, Linux, macOS
- **RAM:** Tối thiểu 512 MB (khuyến nghị 1 GB+)
- **Dung lượng:** ~200 MB (bao gồm thư viện)

---

## 📦 Cài đặt thư viện

### Bước 1 — Clone repository

```bash
git clone https://github.com/NguyenBaAnhKhoi/MD_GUI.git
cd MD_GUI
```

### Bước 2 — Tạo môi trường ảo (khuyến nghị)

```bash
# Windows
python -m venv .venv
.venv\Scripts\activate

# Linux / macOS
python3 -m venv .venv
source .venv/bin/activate
```

### Bước 3 — Chạy script cài đặt tự động

```bash
python setup.py
```

Script `setup.py` sẽ tự động:
- Kiểm tra phiên bản Python
- Cài đặt gói `markitdown` cục bộ từ thư mục `packages/`
- Cài đặt gói `markitdown-ocr` (nếu có)
- Xác minh cài đặt thành công
- Tạo file launcher (`Chay_Giao_Dien.bat` / `chay_giao_dien.sh`)

### Bước 4 — Cài thêm thư viện tùy chọn (nếu cần)

```bash
# Cài tất cả định dạng (khuyến nghị)
pip install -e "packages/markitdown[all]"

# Hoặc chỉ cài định dạng bạn cần
pip install -e "packages/markitdown[pdf]"          # PDF
pip install -e "packages/markitdown[docx]"         # Word
pip install -e "packages/markitdown[pptx]"         # PowerPoint
pip install -e "packages/markitdown[xlsx]"         # Excel
pip install -e "packages/markitdown[xls]"          # Excel cũ
pip install -e "packages/markitdown[epub]"         # EPub
```

> **Không cần cài thêm gì cho Tkinter** — đã có sẵn trong Python chuẩn trên Windows.
> Trên Linux/macOS cần: `sudo apt install python3-tk` (Ubuntu) hoặc `brew install python-tk` (macOS).

---

## 🚀 Cách sử dụng

### Cách 1 — Chạy bằng file Launcher (Windows)

Double-click vào file:

```
Chay_Giao_Dien.bat
```

### Cách 2 — Chạy bằng lệnh Python

```bash
# Nếu dùng môi trường ảo
.venv\Scripts\activate      # Windows
source .venv/bin/activate   # Linux/macOS

python gui.py
```

### Cách 3 — Chạy trực tiếp trên Linux/macOS

```bash
chmod +x chay_giao_dien.sh
./chay_giao_dien.sh
```

### Hướng dẫn trong giao diện

1. **Chọn file đầu vào**: Nhấn nút **"📂 Chọn File"** hoặc nhập đường dẫn trực tiếp
2. **Chọn thư mục lưu** *(tùy chọn)*: Nhấn **"📁 Thư mục"** để chọn nơi lưu file kết quả
3. **Chuyển đổi**: Nhấn **"⚡ Chuyển đổi"** và chờ thanh tiến trình hoàn thành
4. **Xem kết quả**: Nội dung Markdown xuất hiện trong ô xem trước bên phải
5. **Lưu file**: Nhấn **"💾 Lưu File"** hoặc **"📋 Copy"** để sao chép vào clipboard

---

## 🔧 Cách hoạt động

```
[File đầu vào]
      |
      v
[gui.py — Giao diện Tkinter]
      |  Người dùng nhấn "Chuyển đổi"
      v
[Thread riêng biệt]  <-- Không làm đứng giao diện
      |
      v
[MarkItDown Engine]  <-- packages/markitdown/src/markitdown/
      |  Phân tích định dạng file
      |  Gọi converter tương ứng (PDF, DOCX, XLSX...)
      v
[Nội dung Markdown]
      |
      +---> Hiển thị trong ô xem trước (GUI)
      +---> Lưu ra file .md (nếu người dùng chọn lưu)
```

**Luồng xử lý chi tiết:**

1. **Phát hiện định dạng**: MarkItDown tự động nhận diện loại file dựa trên phần mở rộng và MIME type.
2. **Chọn Converter**: Gọi converter phù hợp (`PdfConverter`, `DocxConverter`, `PptxConverter`, v.v.).
3. **Chạy nền**: Quá trình chuyển đổi chạy trên một `Thread` riêng biệt, giao diện vẫn phản hồi bình thường.
4. **Cập nhật UI**: Sau khi xong, kết quả được trả về luồng chính qua `root.after()` của Tkinter để cập nhật giao diện an toàn.

---

## 🧠 Phân tích thuật toán chuyên sâu

> Phần này giải thích **tại sao** phần mềm có thể đọc được hàng chục loại file khác nhau và **cơ chế kỹ thuật** đằng sau từng bước xử lý.

---

### 1. Kiến trúc tổng thể — Pattern "Strategy + Chain of Responsibility"

MarkItDown sử dụng kết hợp hai design pattern:

- **Strategy Pattern**: Mỗi loại file có một *Converter* (chiến lược) riêng biệt. Thêm định dạng mới không cần sửa code cũ.
- **Chain of Responsibility**: Hệ thống thử từng converter theo thứ tự ưu tiên, converter nào nhận xử lý trước thì thắng.

```
MarkItDown (Orchestrator)
    |
    +-- PlainTextConverter     (priority=10, thấp nhất, fallback cuối)
    +-- HtmlConverter          (priority=10)
    +-- ZipConverter           (priority=10)
    +-- PdfConverter           (priority=0)
    +-- DocxConverter          (priority=0)
    +-- XlsxConverter          (priority=0)
    +-- PptxConverter          (priority=0)
    +-- ImageConverter         (priority=0)
    +-- AudioConverter         (priority=0)
    +-- EpubConverter          (priority=0)
    +-- WikipediaConverter     (priority=0, URL đặc biệt)
    +-- YouTubeConverter       (priority=0, URL đặc biệt)
    ... (23 converter tổng cộng)
```

> Số priority **càng nhỏ = ưu tiên càng cao**. Converter đặc thù (priority=0) luôn được thử trước converter tổng quát (priority=10).

---

### 2. Bước 1 — Nhận dạng định dạng file bằng AI (Google Magika)

Đây là **bước quan trọng nhất** — giải thích vì sao phần mềm không bị lừa bởi file đổi tên sai đuôi.

```python
# Trích từ _markitdown.py
self._magika = magika.Magika()
result = self._magika.identify_stream(file_stream)
```

**Google Magika** là mô hình deep learning được Google phát triển và dùng nội bộ để phát hiện loại file. Thay vì chỉ đọc đuôi file (`.pdf`, `.docx`...), Magika:

1. **Đọc byte thực tế** từ nội dung file (magic bytes, cấu trúc nhị phân)
2. **Chạy inference** qua mô hình neural network nhỏ gọn (~30ms)
3. **Trả về MIME type** kèm độ tin cậy (confidence score)

| Tình huống | Cách xử lý |
|---|---|
| File có đuôi `.pdf` và nội dung là PDF | Magika xác nhận → dùng kết quả đã biết |
| File đặt tên sai (`.txt` nhưng thực là `.docx`) | Magika phát hiện → override đuôi file |
| Magika không chắc chắn | Hệ thống thử cả 2: đuôi file và kết quả Magika |
| Magika thất bại hoàn toàn | Fallback về `StreamInfo()` rỗng, thử tất cả converter |

**Kết quả nhận dạng được gói trong `StreamInfo`:**

```python
# _stream_info.py
@dataclass
class StreamInfo:
    mimetype:   str   # vd: "application/pdf"
    extension:  str   # vd: ".pdf"
    charset:    str   # vd: "utf-8" (chỉ với file text)
    filename:   str   # tên file gốc
    local_path: str   # đường dẫn tuyệt đối
    url:        str   # URL nguồn (nếu tải từ internet)
```

---

### 3. Bước 2 — Nhận dạng charset cho file văn bản

Với các file text (HTML, CSV, TXT, XML...), hệ thống cần biết **bảng mã ký tự** để giải mã đúng:

```python
# Trích từ _markitdown.py
stream_page = file_stream.read(4096)   # Đọc 4KB đầu tiên
charset_result = charset_normalizer.from_bytes(stream_page).best()
```

Thư viện **`charset_normalizer`** phân tích tần suất byte để đoán charset:
- UTF-8, UTF-16, UTF-32
- Windows-1252 (Latin)
- Shift-JIS (tiếng Nhật), GBK (tiếng Trung)
- ... và hàng trăm encoding khác

---

### 4. Bước 3 — Cơ chế dispatch: "Accepts → Convert"

Mỗi converter phải triển khai 2 phương thức từ abstract class `DocumentConverter`:

```python
class DocumentConverter:             # _base_converter.py
    def accepts(self, file_stream, stream_info, **kwargs) -> bool:
        # Trả về True nếu converter này có thể xử lý file
        # KHÔNG được đọc file stream (chỉ xem stream_info)
        raise NotImplementedError

    def convert(self, file_stream, stream_info, **kwargs) -> DocumentConverterResult:
        # Thực sự chuyển đổi và trả về Markdown
        raise NotImplementedError
```

**Vòng lặp dispatch trong `_convert()`:**

```python
sorted_registrations = sorted(self._converters, key=lambda x: x.priority)

for stream_info in stream_info_guesses:        # thử từng kết quả nhận dạng
    for converter_registration in sorted_registrations:   # theo thứ tự ưu tiên
        if converter.accepts(file_stream, stream_info):
            result = converter.convert(file_stream, stream_info)
            if result is not None:
                return result   # Thành công! Trả về ngay
```

Minh chứng bằng ví dụ file `.docx`:

```
Stream guesses: [StreamInfo(mimetype="application/vnd.openxmlformats...", ext=".docx")]

Vòng lặp thử:
  PdfConverter.accepts()   -> False (mime không khớp)
  XlsxConverter.accepts()  -> False
  DocxConverter.accepts()  -> True  ✓
  DocxConverter.convert()  -> DocumentConverterResult(markdown="# ...")  ✓ DONE
```

---

### 5. Bước 4 — Xử lý từng định dạng (Pipeline per format)

#### 📄 PDF — `PdfConverter`

```
[Binary stream]
    |
    v
pdfminer.six: layout analysis
    |-- PDFPage (trang)
    |   |-- LTTextBox (vùng text)
    |   |   |-- LTTextLine (dòng)
    |   |   |   |-- LTChar (ký tự với tọa độ x,y)
    |
    v
Sắp xếp theo thứ tự đọc (top->bottom, left->right)
    |
    v
Post-processing: gộp dòng, chuẩn hóa khoảng trắng
    |
    v
[Markdown string]
```

PDF không có cấu trúc ngữ nghĩa (không có "đây là heading") — pdfminer phải **suy luận** từ tọa độ pixel và kích thước font.

#### 📝 Word DOCX — `DocxConverter`

```
[Binary .docx stream (thực ra là file ZIP)]
    |
    v
pre_process_docx(): giải nén ZIP, đọc word/document.xml
    |
    v
mammoth: chuyển XML -> HTML (giữ heading, table, list)
    |
    v
HtmlConverter: HTML -> Markdown (qua markdownify)
    |
    v
[Markdown string]
```

> DOCX thực ra là **ZIP chứa XML**. Đây là lý do đuôi `.docx` không phải binary đặc thù.

#### 📊 Excel XLSX — `XlsxConverter`

```
[Binary .xlsx stream]
    |
    v
openpyxl: đọc workbook, duyệt từng worksheet
    |
    v
Với mỗi sheet:
    for row in sheet.iter_rows():
        cells -> chuỗi text ngăn cách bởi " | "
    |
    v
Format: "| col1 | col2 | col3 |\n|---|---|---|"
    |
    v
[Markdown table string]
```

#### 📊 PowerPoint PPTX — `PptxConverter`

```
[Binary .pptx stream]
    |
    v
python-pptx: duyệt từng Slide
    |
    v
Với mỗi Slide:
    - Title shape  -> ## Tiêu đề slide
    - Text frames  -> paragraphs
    - Tables       -> Markdown table
    - Notes        -> <!-- Speaker notes -->
    - Hình ảnh     -> [nếu có llm_client: gọi LLM mô tả ảnh]
    |
    v
[Markdown string]
```

#### 🌐 HTML — `HtmlConverter` + `markdownify`

```
[HTML string hoặc stream]
    |
    v
BeautifulSoup4: parse DOM tree
    |
    v
markdownify (thư viện): duyệt DOM đệ quy
    - <h1>      -> # Heading
    - <h2>      -> ## Heading
    - <strong>  -> **bold**
    - <em>      -> *italic*
    - <a href>  -> [text](url)
    - <img>     -> ![alt](src)
    - <table>   -> | col | col |\n|---|---|
    - <ul><li>  -> - item
    - <ol><li>  -> 1. item
    |
    v
[Markdown string]
```

#### 📦 ZIP — `ZipConverter` (đệ quy)

```
[.zip stream]
    |
    v
zipfile.ZipFile: liệt kê tất cả file bên trong
    |
    v
Với mỗi file trong ZIP:
    convert_stream(file) -> gọi lại MarkItDown.convert()
    (đệ quy - có thể xử lý ZIP trong ZIP)
    |
    v
Gộp tất cả kết quả lại
    |
    v
[Markdown string]
```

#### 🎵 Audio — `AudioConverter`

```
[.mp3 / .wav / .m4a stream]
    |
    v
Đọc EXIF metadata (nếu có exiftool)
    |
    v
Nếu có llm_client (OpenAI API):
    speech-to-text transcription
Nếu không:
    Chỉ trả về metadata
    |
    v
[Markdown string]
```

---

### 6. Bước 5 — Chuẩn hóa đầu ra (Post-processing)

Sau khi bất kỳ converter nào trả về kết quả, engine áp dụng **chuẩn hóa chung**:

```python
# Trích từ _markitdown.py
res.text_content = "\n".join(
    [line.rstrip() for line in re.split(r"\r?\n", res.text_content)]
)
res.text_content = re.sub(r"\n{3,}", "\n\n", res.text_content)
```

| Quy tắc | Tác dụng |
|---|---|
| `line.rstrip()` | Xóa khoảng trắng thừa cuối mỗi dòng |
| `re.sub(r"\n{3,}", "\n\n")` | Thu gọn 3+ dòng trống liên tiếp thành 2 |
| Normalize `\r\n` | Đồng nhất line ending Windows/Linux |

---

### 7. Kiến trúc Streaming — Không tải toàn bộ file vào RAM

Một điểm mạnh về hiệu năng: MarkItDown xử lý file dưới dạng **binary stream** (`BinaryIO`), không đọc toàn bộ vào bộ nhớ:

```python
# File không seekable -> đọc vào BytesIO buffer
if not stream.seekable():
    buffer = io.BytesIO()
    while True:
        chunk = stream.read(4096)  # Đọc từng 4KB
        if not chunk:
            break
        buffer.write(chunk)

# Mỗi lần converter thử xong, reset stream về đầu
file_stream.seek(cur_pos)  # Đảm bảo converter tiếp theo đọc từ đầu
```

File stream **phải hỗ trợ `seek()`** để nhiều converter có thể thử mà không can thiệp lẫn nhau.

---

### 8. Luồng hoạt động tích hợp GUI (Thread Safety)

Giao diện Tkinter **không thread-safe** — không thể cập nhật widget từ thread phụ. MD_GUI giải quyết bằng:

```python
# gui.py — Luồng chính (UI thread)
def start_conversion(self):
    thread = threading.Thread(
        target=self._conversion_worker,
        args=(file_path,)
    )
    thread.daemon = True
    thread.start()

# Chạy trên thread phụ
def _conversion_worker(self, file_path):
    md = MarkItDown()
    result = md.convert(file_path)       # Có thể mất vài giây
    # Trả về kết quả an toàn về UI thread
    self.root.after(0, self._on_done, result.text_content)

# Chạy lại trên UI thread
def _on_done(self, markdown_text):
    self.preview_text.insert(...)        # OK: đang ở UI thread
```

**`root.after(0, callback)`** là cơ chế Tkinter để lên lịch callback chạy trên main loop — đây là cách duy nhất an toàn để cập nhật giao diện từ thread khác.

---

### 9. Sơ đồ tổng hợp toàn bộ luồng

```
[Người dùng chọn file]
        |
        v
[gui.py] Thread chính khởi động Thread phụ
        |
        v (Thread phụ)
[MarkItDown.convert(file_path)]
        |
        v
[convert_local()] -- Mở file dưới dạng binary stream
        |
        v
[_get_stream_info_guesses()]
    |-- Đọc phần mở rộng file (.pdf, .docx...)
    |-- Magika AI quét byte để xác nhận MIME type
    |-- charset_normalizer đoán encoding (nếu là text)
    |-- Tạo danh sách StreamInfo [guess1, guess2, ...]
        |
        v
[_convert()] -- Vòng lặp dispatch
    for each StreamInfo guess:
        for each Converter (theo priority):
            converter.accepts()?  -- Nếu YES:
                converter.convert()  -- Thực hiện chuyển đổi
                    |
                    v
              [Converter-specific pipeline]
              PDF: pdfminer layout -> text extraction
              DOCX: ZIP -> XML -> mammoth -> HTML -> markdownify
              XLSX: openpyxl -> table -> Markdown table
              PPTX: python-pptx -> slides -> Markdown
              HTML: BeautifulSoup -> markdownify
              Image: EXIF + [LLM caption tùy chọn]
              ZIP: recursive convert mỗi file bên trong
              ...
                    |
                    v
              [DocumentConverterResult]
                    |
        v
[Post-processing]
    Xóa trailing whitespace, chuẩn hóa dòng trống
        |
        v
[root.after(0, callback)] -- Gửi kết quả về UI thread an toàn
        |
        v
[Hiển thị Markdown trong ô xem trước]
[Người dùng lưu / copy]
```

---

## 🛠️ Xử lý tình huống lỗi thường gặp

### ❌ Lỗi: `ModuleNotFoundError: No module named 'markitdown'`

**Nguyên nhân:** Gói `markitdown` chưa được cài vào môi trường Python hiện tại.

**Giải pháp:**
```bash
# Đảm bảo đang trong thư mục dự án và đã kích hoạt venv
python setup.py

# Hoặc cài thủ công
pip install -e "packages/markitdown"
```

---

### ❌ Lỗi: `No module named 'tkinter'`

**Nguyên nhân:** Tkinter chưa được cài trên Linux/macOS.

**Giải pháp:**
```bash
# Ubuntu / Debian
sudo apt-get install python3-tk

# macOS (Homebrew)
brew install python-tk@3.11   # thay 3.11 bằng phiên bản Python của bạn
```

---

### ❌ Lỗi: `pdfminer` hoặc lỗi khi chuyển đổi PDF

**Nguyên nhân:** Thiếu thư viện xử lý PDF.

**Giải pháp:**
```bash
pip install -e "packages/markitdown[pdf]"
```

---

### ❌ Lỗi: `python-docx` hoặc lỗi khi chuyển đổi DOCX

**Nguyên nhân:** Thiếu thư viện xử lý Word.

**Giải pháp:**
```bash
pip install -e "packages/markitdown[docx]"
```

---

### ❌ Lỗi: `openpyxl` hoặc lỗi khi chuyển đổi Excel

**Nguyên nhân:** Thiếu thư viện xử lý Excel.

**Giải pháp:**
```bash
pip install -e "packages/markitdown[xlsx]"
```

---

### ❌ File ảnh không có nội dung hoặc trống

**Nguyên nhân:** Chuyển đổi ảnh chỉ lấy metadata EXIF. Để nhận diện văn bản (OCR) cần dùng LLM.

**Giải pháp:** Tính năng OCR nâng cao yêu cầu API key OpenAI — không bắt buộc cho tính năng cơ bản.

---

### ❌ Giao diện không mở được / crash ngay khi khởi động

**Kiểm tra:**
```bash
# Kiểm tra Python version
python --version

# Kiểm tra cài đặt markitdown
python -c "from markitdown import MarkItDown; print('OK')"

# Chạy trực tiếp để xem lỗi
python gui.py
```

---

### ❌ File `.bat` báo lỗi "python not found"

**Nguyên nhân:** Python chưa được thêm vào PATH hoặc môi trường ảo chưa được kích hoạt.

**Giải pháp:**
1. Chạy lại `python setup.py` để tái tạo file `.bat`
2. Hoặc mở PowerShell, kích hoạt venv rồi chạy `python gui.py`

---

## 📁 Cấu trúc thư mục

```
MD_GUI/
├── gui.py                    <- Giao diện đồ họa chính (Tkinter)
├── setup.py                  <- Script cài đặt tự động
├── Chay_Giao_Dien.bat        <- Launcher Windows (tự động tạo)
├── chay_giao_dien.sh         <- Launcher Linux/macOS (tự động tạo)
├── LICENSE                   <- Giấy phép MIT
├── README.md                 <- Tài liệu này
├── .gitignore                <- Danh sách file bỏ qua Git
├── packages/
│   ├── markitdown/           <- Thư viện MarkItDown (nguồn: Microsoft, MIT)
│   │   └── src/markitdown/   <- Mã nguồn thư viện
│   └── markitdown-ocr/       <- Plugin OCR (tùy chọn)
└── .venv/                    <- Môi trường ảo Python (bỏ qua Git)
```

---

## 📜 Giấy phép

Dự án này được phân phối theo giấy phép **MIT**. Xem chi tiết tại file [LICENSE](./LICENSE).

Giao diện GUI, script cài đặt (`setup.py`, `gui.py`) được phát triển bởi **[NguyenBaAnhKhoi](https://github.com/NguyenBaAnhKhoi)**.

Thư viện `markitdown` trong thư mục `packages/` là phần mềm mã nguồn mở của **Microsoft Corporation** và cũng được phân phối theo giấy phép MIT.

---

<div align="center">

Made with love by [NguyenBaAnhKhoi](https://github.com/NguyenBaAnhKhoi)

</div>
