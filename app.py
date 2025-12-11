import streamlit as st
import tempfile
import os
import traceback

from src.text_extraction import extract_from_image

st.set_page_config(page_title="Waybill OCR Extractor", layout="centered")

st.title("📦 Waybill OCR – Tracking Line Extractor")
st.write("Upload a reverse waybill image to extract the tracking ID containing `_1_`.")

uploaded = st.file_uploader("Upload image", type=["jpg", "jpeg", "png"])

if uploaded:
    # 1) Show uploaded image
    st.image(uploaded, caption="Uploaded Image", use_column_width=True)

    # 2) Save upload to a temp file
    st.write("📁 Saving uploaded file to a temporary path...")
    suffix = os.path.splitext(uploaded.name)[1]
    with tempfile.NamedTemporaryFile(delete=False, suffix=suffix) as tmp:
        tmp.write(uploaded.read())
        temp_path = tmp.name

    st.write(f"✅ File saved at: `{temp_path}`")

    # 3) Run OCR with error handling
    st.write("🔍 Running OCR... please wait.")

    try:
        result = extract_from_image(temp_path)
        st.write("✅ OCR completed.")

        # 4) Show target line
        st.subheader("Extracted Tracking Line (_1_)")
        if result["target_line"]:
            st.code(result["target_line"])
        else:
            st.info("❌ Could not find any line containing `_1_` in the OCR text.")

        # 5) Show full OCR text
        with st.expander("Show Full OCR Output"):
            st.text(result["ocr_text"])

        # 6) Debug info
        st.subheader("Debug info")
        st.json(
            {
                "image_name": result["image_name"],
                "image_path_used": result["image_path"],
            }
        )

    except Exception as e:
        # Show clear error on the page
        st.error(f"❌ OCR failed with error: {e}")
        st.code(traceback.format_exc())

else:
    st.info("Please upload a waybill image to continue.")
