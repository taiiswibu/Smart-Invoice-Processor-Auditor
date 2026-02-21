import streamlit as st
import numpy as np
import cv2
import os

from src.ocr_engine import OCREngine
from src.processor import InvoiceProcessor
from src.database import SIPADatabase


# =========================
# LIMIT THREAD → tránh crash
# =========================
os.environ["OMP_NUM_THREADS"] = "1"
os.environ["MKL_NUM_THREADS"] = "1"


# =========================
# LOAD RESOURCES (SAFE CACHE)
# =========================

@st.cache_resource(show_spinner=False)
def load_ocr():
    return OCREngine()

@st.cache_resource(show_spinner=False)
def load_processor():
    return InvoiceProcessor()

@st.cache_resource(show_spinner=False)
def load_db():
    return SIPADatabase()


# =========================
# MAIN UI
# =========================

def render_ui():
    st.set_page_config(
        page_title="SIPA Auditor",
        page_icon="📑",
        layout="centered"
    )

    st.title("📑 SIPA — Smart Invoice Auditor")
    st.caption("AI đọc hóa đơn + phân tích chi tiêu tự động")

    # session state
    if "result" not in st.session_state:
        st.session_state.result = None

    if "processed" not in st.session_state:
        st.session_state.processed = False


    # =====================
    # UPLOAD IMAGE
    # =====================

    uploaded_file = st.file_uploader(
        "Tải ảnh hóa đơn",
        type=["jpg", "jpeg", "png"]
    )

    # reset state khi upload file mới
    if uploaded_file and not st.session_state.processed:
        st.session_state.result = None


    # =====================
    # PROCESS IMAGE
    # =====================

    if uploaded_file:

        st.image(uploaded_file, caption="Ảnh đã tải lên", width=500)

        if st.button("🚀 Phân tích hóa đơn"):

            with st.spinner("AI đang đọc hóa đơn..."):

                # đọc ảnh memory
                file_bytes = np.asarray(bytearray(uploaded_file.read()), dtype=np.uint8)
                image = cv2.imdecode(file_bytes, cv2.IMREAD_COLOR)

                # OCR
                ocr_engine = load_ocr()
                raw_text = ocr_engine.extract_text(image)

                # NLP
                processor = load_processor()
                data = processor.extract_info(raw_text)

                # DB
                db = load_db()
                db.add_invoice(uploaded_file.name, raw_text, data)

                # save state
                st.session_state.result = data
                st.session_state.processed = True


    # =====================
    # RESULT
    # =====================

    if st.session_state.result:

        st.success("✅ Phân tích hoàn tất")
        st.json(st.session_state.result)


    # =====================
    # QUERY
    # =====================

    st.divider()
    st.subheader("💬 Hỏi AI về lịch sử chi tiêu")

    query = st.text_input("Ví dụ: tháng này tôi tiêu bao nhiêu tiền?")

    if query:
        with st.spinner("Đang truy vấn dữ liệu..."):
            res = load_db().query(query)

        st.write("📊 Kết quả:")
        st.write(res)
