# 📝 Handwritten Math → Digital Converter (Gemini API)

This project converts handwritten math answer sheets (images/PDFs) into **clean, editable digital text** using **Tesseract OCR** and the **Google Gemini API**. It exports the processed content into a formatted **PDF** (with Unicode font support to fix minus sign rendering).

---

## 🚀 Features
- 📥 Upload **handwritten image or PDF**
- 🔎 Extract text with **Tesseract OCR**
- ✨ Clean + format math (LaTeX style) using **Gemini**
- 📑 Export results as **PDF** (minus signs fixed with DejaVu font)
- ✅ Multi-page PDF support
- 📄 Optional export to **Word (.docx)** (can be added)

---

## ⚙️ Setup Instructions

1. **Clone the repository**
    - Replace `YOUR_USERNAME` with your GitHub username.
    - 
        git clone https://github.com/YOUR_USERNAME/math-ocr-gemini.git
        cd math-ocr-gemini

2. **Create virtual environment**
    - 
        python -m venv .venv
    - Activate:
        - Windows (PowerShell):
            
                . .venv\Scripts\Activate.ps1
        - Linux/Mac:
            
                source .venv/bin/activate

3. **Install Python dependencies**
    - Ensure the venv is active, then:
        pip install -r requirements.txt

4. **Install system dependencies**
    - **Windows:** Install Tesseract OCR (e.g., UB Mannheim build) and Poppler for Windows. Add their `bin` folders to PATH.
    - **macOS:** 
        brew install tesseract poppler
    - **Ubuntu/Debian:**
        sudo apt update
        sudo apt install -y tesseract-ocr libtesseract-dev poppler-utils

5. **Add DejaVuSans Font (fix minus sign)**
    - Download `DejaVuSans.ttf` from DejaVu (https://dejavu-fonts.github.io/) and place it in the project root.
    - The app registers this font with ReportLab so Unicode minus (U+2212) and other symbols render correctly.

6. **Configure Gemini API Key**
    - Set Gemini API key as an environment variable:
        - Windows (PowerShell):
            
                setx GEMINI_API_KEY "your_api_key"
                # For current session:
                $env:GEMINI_API_KEY="your_api_key"
        - Linux/Mac (bash/zsh):
            
                export GEMINI_API_KEY="your_api_key"
    - In code the key is read via `os.environ["GEMINI_API_KEY"]`.

7. **Tesseract executable path (if needed)**
    - If `pytesseract` cannot find tesseract, set it in code:
        
            import pytesseract
            pytesseract.pytesseract.tesseract_cmd = r"C:\Program Files\Tesseract-OCR\tesseract.exe"

---

## ▶️ Run the App
- With the virtual environment active:

        streamlit run app.py


---

## 🔧 Git (push) Quick Steps
- Initialize & commit locally:
    
        git init
        git add .
        git commit -m "Initial commit: Handwritten Math OCR + Gemini Converter"
- Create remote repo on GitHub (via website), then:
    
        git remote add origin https://github.com/YOUR_USERNAME/math-ocr-gemini.git
        git branch -M main
        git push -u origin main

---

## ✅ .gitignore (add to repository)
    .venv/
    venv/
    __pycache__/
    *.pyc
    .streamlit/
    .DS_Store
    Thumbs.db

---

## 📦 requirements.txt (paste this into `requirements.txt`)
    streamlit==1.37.1
    pillow==10.4.0
    pytesseract==0.3.13
    pdf2image==1.17.0
    google-generativeai==0.7.2
    reportlab==4.2.2
    python-docx==1.1.2

---

## 📝 app.py notes / hints
- Ensure `DejaVuSans.ttf` is present in project root. The app registers it with ReportLab:
    
        from reportlab.pdfbase import pdfmetrics
        from reportlab.pdfbase.ttfonts import TTFont
        pdfmetrics.registerFont(TTFont("DejaVuSans", "DejaVuSans.ttf"))
- Replace Unicode minus U+2212 with ASCII hyphen if necessary:
    
        cleaned_text = cleaned_text.replace("−", "-")

- For multi-page PDFs, use `pdf2image.convert_from_bytes()` to get images for each page, then run `pytesseract.image_to_string()` on each page and concatenate results.

- Keep API calls to Gemini within a spinner/timeout guard in Streamlit to avoid blocking UI.

---

## 📝 Formal Submission Message (use while uploading)
> **Subject:** Submission of Internship Task – Handwritten Math Assignment Conversion  
>  
> Dear Hiring Team,  
>  
> I am submitting the completed internship task as instructed. The handwritten math answers have been converted into clean, editable digital text and compiled into a well-formatted PDF.  
>  
> Please note: In certain places, the minus sign (–) may appear as a small black box due to font rendering in the PDF. This is purely a formatting issue and does not affect the correctness of the mathematical expressions. I have included the DejaVuSans Unicode font in the project (or replaced the Unicode minus with an ASCII hyphen) to address this.  
>  
> Kindly find the attached file: **Math_Assignment_Converted.pdf**  
>  
> Looking forward to your feedback.  
>  
> Best regards,  
>Varun S

---

## ⚙️ Future extensions (ideas)
- Add **Word (.docx)** export using `python-docx`.
- Add **manual editor** UI for correcting OCR before sending to Gemini.
- Add **batch mode** to process many PDFs/images at once.
- Deploy to **Streamlit Cloud**, **Heroku**, or **Google Cloud Run** (ensure Gemini key & secrets are handled securely).

---

## Troubleshooting
- **Tesseract not found**: confirm tesseract is installed and in PATH, or set `pytesseract.pytesseract.tesseract_cmd`.
- **Poppler errors for pdf2image**: ensure poppler is installed and `pdftoppm` is on PATH.
- **Minus shows as black box**: ensure `DejaVuSans.ttf` is in project root or replace U+2212 with `-`.
- **No Gemini response**: verify `GEMINI_API_KEY` environment variable and network connectivity.

---

## Author
Developed as an internship task solution for handwritten math OCR → digital conversion using Tesseract + Google Gemini.



- Open the Streamlit URL printed in the terminal (usually http://localhost:8501).

---
