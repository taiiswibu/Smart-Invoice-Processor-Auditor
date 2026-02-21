
---

# SIPA: Smart Invoice Processor & Auditor

**SIPA** là một hệ thống tự động hóa quy trình trích xuất và quản lý dữ liệu tài chính từ hóa đơn (đặc biệt tối ưu cho hóa đơn EVN Việt Nam). Dự án kết hợp sức mạnh của **Thị giác máy tính (OCR)** và **Mô hình ngôn ngữ lớn (LLM)** để biến các hình ảnh phi cấu trúc thành dữ liệu số chính xác.

## Tính năng nổi bật

* **Real-time OCR**: Chuyển đổi ảnh hóa đơn (JPG, PNG, JPEG) thành văn bản kỹ thuật số bằng **PaddleOCR**.
* **Intelligent Extraction**: Sử dụng **Qwen 2.5 Coder** để phân tích và cấu trúc hóa dữ liệu sang định dạng JSON (Mã khách hàng, Tổng tiền, Ngày thanh toán...).
* **AI Memory (RAG)**: Lưu trữ lịch sử hóa đơn vào **ChromaDB**, cho phép người dùng hỏi đáp về lịch sử chi tiêu bằng ngôn ngữ tự nhiên.
* **Optimization**: Tối ưu hóa bộ nhớ RAM, cho phép chạy mượt mà trên môi trường CPU-only.

---

## Kiến trúc hệ thống

Hệ thống được xây dựng trên 4 tầng công nghệ chính:

1. **Vision Layer**: PaddleOCR (v2.8+) xử lý nhận diện văn bản đa hướng.
2. **Language Layer**: Ollama (Qwen 2.5) đảm nhận logic phân tích và kiểm soát dữ liệu.
3. **Memory Layer**: ChromaDB đóng vai trò là cơ sở dữ liệu Vector để truy xuất ngữ cảnh.
4. **Interface**: Streamlit Dashboard cung cấp giao diện tương tác trực quan.

---

## Cài đặt & Triển khai

### 1. Yêu cầu hệ thống

* Python 3.11+
* RAM tối thiểu: 8GB
* OS: Windows/Linux

### 2. Cài đặt môi trường

Để tránh các lỗi xung đột framework và lỗi biên dịch thư viện C++, hãy chạy lệnh sau:

```
# Cài đặt các gói Binary để tránh lỗi PyMuPDF và scikit-image
pip install --only-binary=:all: pymupdf scikit-image opencv-python imgaug pyclipper shapely

# Cài đặt các thư viện AI chính
pip install paddlepaddle==2.6.2 paddleocr>=2.8.1 streamlit chromadb ollama

```

### 3. Khởi chạy

Sử dụng lệnh sau để bypass các bước kiểm tra máy chủ và tăng tốc độ khởi động:

```powershell
$env:PADDLE_PDX_DISABLE_MODEL_SOURCE_CHECK="True"; streamlit run run.py

```

---

##  Giải pháp kỹ thuật (Technical Highlights)

Trong quá trình phát triển, dự án đã giải quyết thành công các thách thức:

* **Framework Patching**: Sử dụng kỹ thuật **Monkey-patching** để khắc phục lỗi `AttributeError` trong nhân PaddlePaddle khi chạy trên môi trường Windows.
* **RAM Management**: Tối ưu hóa việc nạp mô hình bằng `@st.cache_resource`, giúp giảm thời gian Inference xuống gấp 10 lần sau lần chạy đầu tiên.
* **Error Handling**: Xây dựng cơ chế lọc `NoneType` và `PIR API` flags để đảm bảo tính ổn định của hệ thống trên các dòng CPU Ryzen/Intel đời mới.

---

