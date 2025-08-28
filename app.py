import streamlit as st
import pytesseract
from PIL import Image
from pdf2image import convert_from_bytes
import google.generativeai as genai
import os
from reportlab.lib.pagesizes import A4
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
import io

# =========================
# 1) Configure Gemini API
# =========================
GEMINI_API_KEY = os.environ.get("GEMINI_API_KEY")
if not GEMINI_API_KEY:
    st.error("⚠️ GEMINI_API_KEY not found. Please set it as an environment variable.")
else:
    genai.configure(api_key=GEMINI_API_KEY)

# =========================
# 2) Setup ReportLab Fonts
# =========================
try:
    pdfmetrics.registerFont(TTFont("DejaVuSans", "DejaVuSans.ttf"))  # Ensure this font file is in your project folder
    pdf_style = ParagraphStyle("Body", fontName="DejaVuSans", fontSize=11, leading=14)
except:
    st.warning("DejaVuSans.ttf not found. Minus signs may appear as black boxes in PDF.")
    pdf_style = getSampleStyleSheet()["Normal"]

# =========================
# 3) Streamlit UI
# =========================
st.title("✍ Handwritten Math → Digital Converter (Gemini)")

uploaded_file = st.file_uploader("Upload Handwritten Image/PDF", type=["png", "jpg", "jpeg", "pdf"])

if uploaded_file:
    st.info("📥 File uploaded successfully!")

    # ----------------------
    # Step A: OCR extraction
    # ----------------------
    raw_text = ""

    if uploaded_file.type == "application/pdf":
        st.write("📑 Processing multi-page PDF...")
        images = convert_from_bytes(uploaded_file.read())
        for page_num, img in enumerate(images, start=1):
            text = pytesseract.image_to_string(img)
            raw_text += f"\n\n--- Page {page_num} ---\n{text}"
    else:
        image = Image.open(uploaded_file)
        raw_text = pytesseract.image_to_string(image)

    st.subheader("📝 OCR Extracted Text")
    st.text_area("Raw OCR Output", raw_text, height=200)

    # ----------------------
    # Step B: Gemini cleanup
    # ----------------------
    if st.button("✨ Convert with Gemini"):
        model = genai.GenerativeModel("gemini-pro")
        prompt = f"""Clean this OCR output and format into editable, digital math text.
        If equations are detected, render them in clear LaTeX style. Avoid OCR mistakes.

        OCR text:
        {raw_text}
        """

        with st.spinner("Calling Gemini..."):
            response = model.generate_content(prompt)

        cleaned_text = response.text if response else "⚠️ No response from Gemini."

        # Replace Unicode minus (U+2212) with ASCII hyphen
        cleaned_text = cleaned_text.replace("−", "-")

        st.subheader("✅ Cleaned Math Text")
        st.text_area("Editable Output", cleaned_text, height=300)

        # ----------------------
        # Step C: Export options
        # ----------------------
        buffer = io.BytesIO()
        doc = SimpleDocTemplate(buffer, pagesize=A4)
        story = [Paragraph("Handwritten Math - Digital Conversion", getSampleStyleSheet()["Title"]), Spacer(1, 20)]
        story.append(Paragraph(cleaned_text.replace("\n", "<br/>"), pdf_style))
        doc.build(story)

        st.download_button("📥 Download PDF", buffer.getvalue(), file_name="Converted_Math.pdf", mime="application/pdf")
