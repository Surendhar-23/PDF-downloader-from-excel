import os
import re
import pandas as pd
import requests


EXCEL_FILE = "loan_notices.xlsx"
LOAN_NO_COLUMN = "Loan ID"
URL_COLUMN = "Notice Link"
START_ROW = 1
END_ROW = 100
OUTPUT_DIR = "downloads"


def download_pdfs(
    excel_file,
    loan_no_column,
    url_column,
    start_row,
    end_row,
    output_dir,
):
    os.makedirs(output_dir, exist_ok=True)

    df = pd.read_excel(excel_file)

    start_idx = max(0, start_row - 1)
    end_idx = min(len(df), end_row)

    for idx in range(start_idx, end_idx):
        try:
            loan_no = str(df.at[idx, loan_no_column]).strip()
            url = str(df.at[idx, url_column]).strip()

            if not loan_no or not url:
                print(f"Skipping row {idx + 1}")
                continue

            loan_no = re.sub(r'[<>:"/\\|?*]', "_", loan_no)

            print(f"Downloading {loan_no}...")

            response = requests.get(url, stream=True, timeout=60)
            response.raise_for_status()

            output_file = os.path.join(
                output_dir,
                f"{loan_no}.pdf"
            )

            with open(output_file, "wb") as f:
                for chunk in response.iter_content(chunk_size=8192):
                    if chunk:
                        f.write(chunk)

            print(f"Saved: {output_file}")

        except Exception as e:
            print(f"Failed row {idx + 1}: {e}")


if __name__ == "__main__":
    download_pdfs(
        excel_file=EXCEL_FILE,
        loan_no_column=LOAN_NO_COLUMN,
        url_column=URL_COLUMN,
        start_row=START_ROW,
        end_row=END_ROW,
        output_dir=OUTPUT_DIR,
    )