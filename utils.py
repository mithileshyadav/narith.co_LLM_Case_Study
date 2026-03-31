import pandas as pd
import os
import json

def save_output(data, output_dir):
    os.makedirs(output_dir, exist_ok=True)

    # Save JSON
    with open(f"{output_dir}/{data['document_id']}_tables.json", "w") as f:
        json.dump(data, f, indent=4)

    excel_path = f"{output_dir}/{data['document_id']}.xlsx"

    for table in data["tables"]:
        df = pd.DataFrame(table["rows"], columns=table["columns"])

        # CSV
        df.to_csv(
            f"{output_dir}/{data['document_id']}_table_{table['table_id']}.csv",
            index=False
        )

        # Excel
        with pd.ExcelWriter(
            excel_path,
            mode='a' if os.path.exists(excel_path) else 'w'
        ) as writer:
            df.to_excel(
                writer,
                sheet_name=f"Table_{table['table_id']}",
                index=False
            )