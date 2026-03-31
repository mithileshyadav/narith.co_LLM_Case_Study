from langchain_openai import ChatOpenAI
import json
import os
from dotenv import load_dotenv
load_dotenv()
key = os.getenv("OPENAI_API_KEY")
llm = ChatOpenAI(model_name="gpt-4",api_key= key, temperature=0)

"""
I have used the prompt techniques-
=================================
Instruction-based Prompting
Role-based Prompting
Output Format Constraining (Structured Prompting)
Rule-based Constraints
Context Injection
Implicit Few-shot

"""
def extract_tables(text, document_id):

    prompt = f"""
    You are an expert system for extracting tables from documents.

    The input text may contain narrative text, headers, footers, and tables.

    Your task:
    - Extract ONLY tables
    - Ignore all narrative text
    - Identify correct columns and rows
    - Handle multi-line cells
    - Merge multi-page tables if they continue

    Return JSON in this format:
    {{
    "document_id": "{document_id}",
    "tables": [
        {{
        "table_id": 1,
        "page_start": 1,
        "page_end": 1,
        "title": "table title if available",
        "columns": ["col1", "col2"],
        "rows": [
            ["val1", "val2"]
        ]
        }}
    ]
    }}

    Rules:
    - Do NOT include explanation
    - Output ONLY valid JSON
    - Preserve numeric values exactly

    Text:
    {text}
    """

    response = llm.invoke(prompt)
    return json.loads(response.content)