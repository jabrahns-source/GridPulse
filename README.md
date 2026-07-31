# GridPulse

[![CI](https://github.com/jabrahns-source/GridPulse/actions/workflows/ci.yml/badge.svg)](https://github.com/jabrahns-source/GridPulse/actions/workflows/ci.yml)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)

**Kerna-Ledger GridPulse Demo — Live Scope 2 Receipt with Penalty Clock**

Part of **Even The Odds Foundry** / **Kerna-Ledger VCI**.

## Overview

GridPulse is a live, browser-based demonstration of deterministic Scope 2 emissions receipt generation and SB 253 compliance window tracking. It produces cryptographically flavored (demo) signed receipts and maintains a real-time penalty clock aligned with California climate disclosure requirements.

## Features

- Live generation of Scope 2 compliance receipts
- Real-time SB 253 365-day compliance countdown with warning/critical thresholds
- System status monitor showing Kerna-Ledger VCI uptime and determinism checks
- Pure client-side (no backend required for the demo)

## Usage

Open `index.html` in any modern browser, or serve via GitHub Pages / static host.

```bash
# Local preview
python -m http.server 8000
# then visit http://localhost:8000
```

## Integration

This demo surfaces the receipt and penalty-clock concepts used in the broader Kerna-Ledger VCI and VERA packet runtime. For production cryptographic signing, Merkle anchoring, and CAISO data integration see:

- [kerna-ledger](https://github.com/jabrahns-source/kerna-ledger)
- [kerna-ledger-vci](https://github.com/jabrahns-source/kerna-ledger-vci)
- [vera-enterprise-engine](https://github.com/jabrahns-source/vera-enterprise-engine)
- [Q-Reg](https://github.com/jabrahns-source/Q-Reg)

## License

MIT

---

*Even The Odds Foundry — deterministic compliance infrastructure.*
