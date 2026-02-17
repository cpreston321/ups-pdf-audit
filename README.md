# UPS Fee Audit

Extracts data from UPS PDF invoices and produces a summary Excel spreadsheet.

## Downloads

Prebuilt binaries for macOS and Windows are available from the [Actions](../../actions) tab. Download the artifact for your platform.

## Usage

### Windows

1. Download `ups-fee-audit-Windows` from the Actions tab (it's a `.exe`)
2. **Drag and drop** a `.zip` file of invoices onto `ups-fee-audit.exe` — a console window will open, process the files, and output the Excel
3. Or run from Command Prompt / PowerShell:
   ```
   ups-fee-audit.exe C:\path\to\invoices.zip
   ```

The console window stays open after finishing so you can see the results. Press Enter to close it.

### macOS

1. Download `ups-fee-audit-macOS` from the Actions tab
2. Open Terminal and make it executable:
   ```
   chmod +x ups-fee-audit
   ```
3. Run it:
   ```
   ./ups-fee-audit path/to/invoices.zip
   ```

macOS may block it the first time — go to **System Settings > Privacy & Security** and click "Allow Anyway", then run again.

### Both platforms

- The output `ups_fee_audit.xlsx` is created in the same folder as the zip file
- You can also pass a folder of PDFs instead of a zip:
  ```
  ./ups-fee-audit path/to/invoices/
  ```

## Extracted Fields

- Invoice Date, Invoice Number, Account Number
- Amount Due This Period, Amount Outstanding (prior invoices), Total Amount Outstanding
- Incentive Savings
- Outbound, Inbound
- Adjustments & Other Charges, Service Charges

## Development

Requires [uv](https://docs.astral.sh/uv/).

```bash
uv sync              # Install dependencies
uv run main.py       # Run against local invoices/ folder
```

### Building locally

```bash
uv sync --group dev
uv run pyinstaller --onefile --name ups-fee-audit main.py
# Binary output: dist/ups-fee-audit
```
