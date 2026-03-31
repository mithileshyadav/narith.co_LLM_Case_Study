import argparse
import os
from extractor import extract_text_from_pdf
from llm_handler import extract_tables
from utils import save_output

def main(input_dir, output_dir):
    files = [f for f in os.listdir(input_dir) if f.endswith(".pdf")]

    for file in files:
        path = os.path.join(input_dir, file)
        doc_id = file.replace(".pdf", "")

        print(f"Processing {file}...")

        text = extract_text_from_pdf(path)
        tables = extract_tables(text, doc_id)
        save_output(tables, output_dir)

        print(f"Done {file}")

if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--input", required=True)
    parser.add_argument("--output", required=True)

    args = parser.parse_args()
    main(args.input, args.output)