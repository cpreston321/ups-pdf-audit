import os
import re
import pdfplumber
import pandas as pd

# ===== CONFIG =====
pdf_folder = "invoices"
output_excel = "ups_fee_audit.xlsx"

# ===== REGEX PATTERNS =====
patterns = {
    "Invoice Date": r"Invoice Date:?\s+(.+?)(?:\n|Invoice)",
    "Invoice Number": r"Invoice (?:Number|No\.):?\s+(\S+)",
    "Account Number": r"Account (?:Number|No\.):?\s+(\S+)",
    "Amount Due This Period": r"Amount [Dd]ue [Tt]his [Pp]eriod\s+(?:\$|USD)\s*([\d,]+\.\d{2})",
    "Amount Outstanding (prior invoices)": r"Amount Outstanding \(prior invoices\)\s+\$\s*([\d,]+\.\d{2})",
    "Total Amount Outstanding": r"Total Amount Outstanding\s+\$\s*([\d,]+\.\d{2})",
    "Incentive Savings": r"Total incentive savings this period\s+\$\s*([\d,]+\.\d{2})",
    "Outbound": r"\d+\s+UPS WorldShip\s+\$\s*([\d,]+\.\d{2})",
    "Inbound": r"Collect\s+\$\s*([\d,]+\.\d{2})",
    "Adjustments & Other Charges": r"Adjustments & Other Charges\s+\$\s*([\d,]+\.\d{2})",
    "Service Charges": r"Service Charges\s+\$\s*([\d,]+\.\d{2})",
}

money_fields = {
    "Amount Due This Period",
    "Amount Outstanding (prior invoices)",
    "Total Amount Outstanding",
    "Incentive Savings",
    "Outbound",
    "Inbound",
    "Adjustments & Other Charges",
    "Service Charges",
}


def process_pdf(pdf_path):
    """Extract summary data from page 1 of a UPS invoice."""
    data = {field: None for field in patterns}
    with pdfplumber.open(pdf_path) as pdf:
        text = pdf.pages[0].extract_text() or ""
        # Fall back to all pages if key fields missing from page 1
        if "Amount Due This Period" not in text and len(pdf.pages) > 1:
            text = "\n".join(p.extract_text() or "" for p in pdf.pages)

    for field, pattern in patterns.items():
        match = re.search(pattern, text, re.IGNORECASE)
        if match:
            value = match.group(1).strip()
            if field in money_fields:
                data[field] = float(value.replace(",", ""))
            else:
                data[field] = value

    data["_source_file"] = os.path.basename(pdf_path)
    return data


# ===== PROCESS ALL PDFs =====
all_data = []
pdf_files = sorted(
    f for f in os.listdir(pdf_folder) if f.lower().endswith(".pdf")
)

print(f"Processing {len(pdf_files)} invoices...")
for f in pdf_files:
    path = os.path.join(pdf_folder, f)
    try:
        row = process_pdf(path)
        all_data.append(row)
    except Exception as e:
        print(f"  Error processing {f}: {e}")

# ===== SAVE TO EXCEL =====
df = pd.DataFrame(all_data)

# Sort by invoice date
df["_sort_date"] = pd.to_datetime(df["Invoice Date"], format="mixed", dayfirst=False)
df = df.sort_values("_sort_date").drop(columns=["_sort_date", "_source_file"])
df = df.reset_index(drop=True)

df.to_excel(output_excel, index=False)
print(f"Saved {len(df)} invoices to {output_excel}")
