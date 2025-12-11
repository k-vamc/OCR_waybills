# OCR Waybill Project

This project performs OCR on reverse waybill images using **local Tesseract OCR**
(no Google/Azure/AWS). It extracts the tracking line that contains `_1_`
(for example: `163233702292313922_1_lWV`).

## Project Structure

```text
ocr_waybill_project/
├── app.py
├── README.md
├── requirements.txt
├── src/
│   ├── __init__.py
│   ├── ocr_engine.py
│   ├── preprocessing.py
│   ├── text_extraction.py
├── data/
│   └── images/
├── results/
│   └── extracted_lines.json
├── tests/
└── notebooks/
