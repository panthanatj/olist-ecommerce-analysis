import pandas as pd
from pathlib import Path

excel = Path("excel")
sheets = {
    "monthly_revenue": "monthly_revenue.csv",
    "category_revenue": "category_revenue.csv",
    "state_summary": "state_summary.csv",
    "freight_vs_reviews": "freight_vs_reviews.csv",
}

with pd.ExcelWriter(excel / "olist_summary.xlsx", engine="openpyxl") as writer:
    for sheet, file in sheets.items():
        df = pd.read_csv(excel / file)
        df.to_excel(writer, sheet_name=sheet, index=False)
        ws = writer.sheets[sheet]
        for col in ws.columns:
            width = max(len(str(c.value)) if c.value is not None else 0 for c in col) + 2
            ws.column_dimensions[col[0].column_letter].width = min(width, 40)

print("Saved excel/olist_summary.xlsx")