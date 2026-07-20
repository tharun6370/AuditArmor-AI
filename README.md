<h1 align="center">AuditArmor AI Local LLM Legal & Compliance Auditor</h1>

<p align="center">
  <strong>Local-first legal and compliance auditing assistant powered by local LLMs</strong>
</p>

<p align="center">
  <a href="https://github.com/tharun6370/AuditArmor-AI-Local-LLM-Legal-Compliance-Auditor/actions/workflows/ci.yml"><img src="https://github.com/tharun6370/AuditArmor-AI-Local-LLM-Legal-Compliance-Auditor/actions/workflows/ci.yml/badge.svg" alt="CI"></a>
  <a href="https://github.com/tharun6370/AuditArmor-AI-Local-LLM-Legal-Compliance-Auditor/releases/latest"><img src="https://img.shields.io/github/v/release/tharun6370/AuditArmor-AI-Local-LLM-Legal-Compliance-Auditor?color=blue" alt="Latest release"></a>
  <a href="LICENSE"><img src="https://img.shields.io/badge/license-AGPL--3.0-blue.svg" alt="License"></a>
  <a href="https://github.com/tharun6370/AuditArmor-AI-Local-LLM-Legal-Compliance-Auditor/commits/main"><img src="https://img.shields.io/github/last-commit/tharun6370/AuditArmor-AI-Local-LLM-Legal-Compliance-Auditor" alt="Last commit"></a>
  <a href="https://github.com/tharun6370/AuditArmor-AI-Local-LLM-Legal-Compliance-Auditor"><img src="https://img.shields.io/github/languages/code-size/tharun6370/AuditArmor-AI-Local-LLM-Legal-Compliance-Auditor" alt="Code size"></a>
</p>

<p align="center">
  <a href="https://github.com/tharun6370/AuditArmor-AI-Local-LLM-Legal-Compliance-Auditor/issues"><img src="https://img.shields.io/github/issues/tharun6370/AuditArmor-AI-Local-LLM-Legal-Compliance-Auditor.svg" alt="Issues"></a>
  <a href="https://github.com/tharun6370/AuditArmor-AI-Local-LLM-Legal-Compliance-Auditor/pulls"><img src="https://img.shields.io/badge/PRs-welcome-brightgreen.svg" alt="PRs Welcome"></a>
  <a href="https://github.com/tharun6370/AuditArmor-AI-Local-LLM-Legal-Compliance-Auditor/stargazers"><img src="https://img.shields.io/github/stars/tharun6370/AuditArmor-AI-Local-LLM-Legal-Compliance-Auditor.svg" alt="Stars"></a>
  <a href="https://github.com/tharun6370/AuditArmor-AI-Local-LLM-Legal-Compliance-Auditor/discussions"><img src="https://img.shields.io/github/discussions/tharun6370/AuditArmor-AI-Local-LLM-Legal-Compliance-Auditor" alt="Discussions"></a>
</p>

<p align="center">
  <img src="docs/images/hero.png" alt="AuditArmor AI Local LLM Legal & Compliance Auditor" width="800">
</p>

---

AuditArmor AI Local LLM Legal & Compliance Auditor helps teams review legal and compliance documents locally, using local LLMs and private-by-design workflows.

## Features

| Feature | Description |
|---------|-------------|
| Bank Statement Parsing | Auto-import from HDFC, SBI, ICICI, Axis, Kotak (PDF, CSV, XLSX) |
| Smart Categorization | Auto-categorize transactions into 20+ income/expense categories |
| Tax Computation | ITR-3 and ITR-4 (44ADA) with old vs new regime comparison |
| Deduction Tracking | Sections 80C, 80D, 80CCD(1B), 80E, 80G, 80TTA, and more |
| TDS Credits | Import from Form 26AS or manual entry |
| Advance Tax Schedule | Quarterly installment breakdowns |
| Filing Automation | Browser-based filing on incometax.gov.in (credentials never stored) |
| PDF Reports | Professional ITR summary with full tax breakdown |
| Capital Gains | Track trading income from Zerodha, Groww, IndMoney |
| Desktop App | Native desktop via Tauri (macOS, Windows, Linux) |
| Mobile App | Android and iOS via Capacitor |

## Screenshots

### Dashboard
<img src="docs/images/dashboard.png" alt="AuditArmor AI Dashboard" width="800">

Real-time overview of your income, expenses, tax liability, and effective rate. Switch-regime suggestion shows how much you'd save.

### Tax Computation
<img src="docs/images/tax.png" alt="Old vs New Regime Comparison" width="800">

Side-by-side comparison of old and new tax regimes with automatic recommendation. Handles ITR-3 and ITR-4 (44ADA presumptive) with all deductions, surcharge, cess, and TDS credit.

### Transactions
<img src="docs/images/transactions.png" alt="Transactions List" width="800">

Auto-categorized transactions imported from bank statements. Filter by type and category, search by narration, confirm AI-suggested categories.

### Filing Automation
<img src="docs/images/filing.png" alt="ITR Filing" width="800">

One-click browser-based review on the official compliance workflows. Your credentials never touch AuditArmor AI — you enter them directly in the platform.

### Capital Gains
<img src="docs/images/capital-gains.png" alt="Capital Gains Tracking" width="800">

Track short-term and long-term capital gains from Zerodha, Groww, and IndMoney statements with grandfathering and indexation support.

### Upload & Settings
<img src="docs/images/upload.png" alt="Upload Bank Statements" width="400"> <img src="docs/images/settings.png" alt="Settings" width="400">

> All screenshots show synthetic demo data. Your real data stays on your device.

## Quick Start

```bash
# Clone the repo
git clone https://github.com/tharun6370/AuditArmor-AI-Local-LLM-Legal-Compliance-Auditor.git
cd auditarmor-ai-local-llm-legal-compliance-auditor

# Install dependencies
make setup

# Run development servers (backend + frontend)
make dev
```

Backend runs on `http://localhost:8000`, frontend on `http://localhost:3000`.

### Prerequisites

- Python 3.12+
- Node.js 20+
- Git

## Tech Stack

| Layer | Technology |
|-------|------------|
| Frontend | Next.js 16, React 19, TypeScript, Tailwind CSS 4, Zustand |
| Backend | Python, FastAPI, Pydantic, SQLite (aiosqlite) |
| Desktop | Tauri 2 (Rust) |
| Mobile | Capacitor 8 (Android + iOS) |
| PDF Parsing | pdfplumber, pikepdf |
| Filing | Playwright (browser automation) |

## Project Structure

```
auditarmor-ai-local-llm-legal-compliance-auditor/
  backend/
    main.py          # FastAPI app entry point
    parsers/         # Bank statement parsers (HDFC, SBI, ICICI, Axis, Kotak, ...)
    tax/             # Tax computation engine (old/new regime, ITR-3/4)
    categorizer/     # Auto-categorization rules and keywords
    db/              # SQLite models and database layer
    routes/          # API route handlers
  frontend/
    src/app/         # Next.js pages (dashboard, upload, transactions, tax, filing)
    src/components/  # Reusable UI components
    src/store/       # Zustand state management
  src-tauri/         # Tauri desktop app shell
  cloud/             # Cloud deployment (Dockerfile)
  tests/             # Pytest test suite
  scripts/           # Dev and build scripts
```

## Supported Banks

- HDFC Bank (PDF, CSV)
- State Bank of India (PDF, XLSX)
- ICICI Bank (PDF, XLS)
- Axis Bank (PDF, CSV)
- Kotak Mahindra Bank (PDF, CSV)
- Form 26AS (TDS statements)
- Zerodha (trading statements)
- Groww (mutual fund statements)
- IndMoney (mutual fund statements)

> Want to contribute? [Open an issue](https://github.com/tharun6370/AuditArmor-AI-Local-LLM-Legal-Compliance-Auditor/issues/new?template=feature_request.md) or submit a PR!

## Privacy

All your financial data stays on your device. No accounts, no tracking, no ads. See our full [Privacy Policy](privacy.md).

## Contributing

We welcome contributions! Please read our [Contributing Guide](CONTRIBUTING.md) to get started.

Look for issues labeled [`good first issue`](https://github.com/tharun6370/AuditArmor-AI-Local-LLM-Legal-Compliance-Auditor/labels/good%20first%20issue) if you're new to the project.

## License

AuditArmor AI Local LLM Legal & Compliance Auditor is licensed under the [GNU Affero General Public License v3.0](LICENSE).

This means you can freely use, modify, and distribute this software, but any modified version that is deployed as a service must also be open sourced under the same license.

## Support

- [Report a Bug](https://github.com/tharun6370/AuditArmor-AI-Local-LLM-Legal-Compliance-Auditor/issues/new?template=bug_report.md)
- [Request a Feature](https://github.com/tharun6370/AuditArmor-AI-Local-LLM-Legal-Compliance-Auditor/issues/new?template=feature_request.md)
- [Security Issues](SECURITY.md)
