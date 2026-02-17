# UPS Fee Audit

Extracts data from UPS PDF invoices and produces a summary Excel spreadsheet.

## Usage

Drag a `.zip` file containing PDF invoices onto the `ups-fee-audit` binary, or run from the command line:

```
./ups-fee-audit invoices.zip
```

The output `ups_fee_audit.xlsx` will be created next to the zip file.

You can also pass a folder of PDFs directly:

```
./ups-fee-audit path/to/invoices/
```

## Extracted Fields

- Invoice Date, Invoice Number, Account Number
- Amount Due This Period, Amount Outstanding (prior invoices), Total Amount Outstanding
- Incentive Savings
- Outbound, Inbound, Chargeback
- Adjustments & Other Charges, Service Charges
- Fuel Surcharge, Shipping Charge Corrections

## Downloads

Prebuilt binaries for macOS and Windows are available from the [Actions](../../actions) tab. Download the artifact for your platform.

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
