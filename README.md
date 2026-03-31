# Table Extraction using LLM

## Run
python main.py --input ./input --output ./output

## Approach
- Extract text using pdfplumber
- Apply OCR if needed
- Use OpenAI (via LangChain) to extract tables
- Export JSON, CSV, Excel

## Assumptions
- Tables are correctly represented in text
- LLM handles multi-page tables

## Trade-offs
- LLM cost vs accuracy
- Faster alternatives: Camelot, Tabula


## Run the main.py
python main.py --input ./input --output ./output