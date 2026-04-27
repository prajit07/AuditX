# Blockchain-Augmented Agentic GRC Framework

A comprehensive Governance, Risk, and Compliance (GRC) framework that automates compliance auditing and makes evidence tamper-proof using blockchain technology.

## Overview

This framework implements an automated agent that collects system security evidence, hashes it with SHA-256, and anchors the hash in a blockchain ledger. Auditors can independently verify that nothing was tampered with, ensuring the integrity of compliance evidence.

## Features

- **Automated Evidence Collection**: Collects system security configurations (firewall, antivirus, OS version, password policy)
- **Blockchain Evidence Storage**: SHA-256 hashing and blockchain ledger for tamper-proof evidence
- **Compliance Engine**: Rule-based compliance evaluation against ISO 27001, NIST, and GDPR standards
- **ML Anomaly Detection**: Isolation Forest for detecting anomalous compliance patterns
- **Risk Assessment**: ALE (Annual Loss Expectancy) based risk calculation
- **Agent Attestation**: RSA digital signatures for agent authentication
- **Interactive Dashboard**: Streamlit-based real-time monitoring dashboard

## Architecture

```
+-------------------+      +------------------------+      +---------------------+
| Evidence          |----->| Agentic Compliance     |----->| Blockchain Evidence |
| Collection Module |      | Engine                 |      | Storage (Ledger)    |
| (Firewall, AV,    |      | (Rule-based + ML       |      | (SHA-256 hashes,    |
|  OS, Password)    |      |  Isolation Forest)     |      |  chained blocks)    |
+-------------------+      +------------------------+      +---------------------+
                                     |                              |
                                     v                              v
                           +------------------+          +---------------------+
                           | Risk Assessment  |          | Compliance Mapping  |
                           | Engine (ALE)     |          | (ISO 27001, NIST,   |
                           | Risk = P x I     |          |  GDPR)              |
                           +------------------+          +---------------------+
                                     |
                                     v
                           +------------------+
                           | Dashboard        |
                           | (Streamlit)      |
                           +------------------+
```

## Tech Stack

- **Language**: Python 3.10+
- **Backend API**: FastAPI
- **Hashing**: SHA-256 (hashlib)
- **Evidence Storage**: Text files
- **Blockchain Ledger**: JSON file (local) / Distributed for production
- **ML Anomaly Detection**: Isolation Forest (scikit-learn)
- **Dashboard**: Streamlit
- **Agent Attestation**: RSA digital signatures (cryptography lib)
- **Smart Contracts (optional)**: Solidity on Ethereum/Polygon or Hyperledger

## Project Structure

```
blockchain-grc/
├── app/
│   ├── __init__.py
│   ├── main.py                  # FastAPI app entry point
│   ├── models/
│   │   ├── __init__.py
│   │   ├── evidence.py          # Evidence data models
│   │   ├── blockchain.py        # Block & Blockchain models
│   │   ├── compliance.py        # Compliance rule models
│   │   └── risk.py              # Risk assessment models
│   ├── services/
│   │   ├── __init__.py
│   │   ├── evidence_collector.py    # System info collector
│   │   ├── blockchain_service.py    # Hash + chain management
│   │   ├── compliance_engine.py     # Rule-based + ML engine
│   │   ├── risk_engine.py           # ALE risk calculator
│   │   ├── attestation.py           # Agent digital signatures
│   │   └── anomaly_detector.py      # Isolation Forest module
│   ├── api/
│   │   ├── __init__.py
│   │   ├── evidence_routes.py
│   │   ├── compliance_routes.py
│   │   ├── blockchain_routes.py
│   │   └── risk_routes.py
│   └── compliance_mappings/
│       ├── iso27001.json
│       ├── nist.json
│       └── gdpr.json
├── data/
│   ├── evidence/                # Stored evidence text files
│   └── ledger.json              # Blockchain ledger
├── dashboard/
│   └── app.py                   # Streamlit dashboard
├── contracts/                   # (Optional) Solidity smart contracts
│   └── EvidenceVerifier.sol
├── tests/
│   ├── test_evidence.py
│   ├── test_blockchain.py
│   ├── test_compliance.py
│   └── test_attacks.py          # Tamper/replay attack tests
├── requirements.txt
└── README.md
```

## Installation

### Prerequisites

- Python 3.10 or higher
- pip package manager

### Setup

1. Clone the repository:
```bash
git clone <repository-url>
cd blockchain-grc
```

2. Install dependencies:
```bash
pip install -r requirements.txt
```

3. Create necessary directories:
```bash
mkdir -p data/evidence
```

## Usage

### Starting the FastAPI Backend

Run the FastAPI server:

```bash
uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
```

The API will be available at `http://localhost:8000`

API documentation (Swagger UI): `http://localhost:8000/docs`

### Starting the Streamlit Dashboard

In a new terminal, run:

```bash
streamlit run dashboard/app.py
```

The dashboard will be available at `http://localhost:8501`

## API Endpoints

### Evidence

- `POST /api/evidence/collect` - Collect system evidence and store in blockchain
- `POST /api/evidence/verify/{evidence_id}` - Verify evidence integrity
- `GET /api/evidence/list` - List all evidence files

### Compliance

- `GET /api/compliance/evaluate` - Run compliance evaluation
- `GET /api/compliance/rules` - Get all compliance rules

### Blockchain

- `GET /api/blockchain/chain` - Get full blockchain ledger
- `GET /api/blockchain/verify` - Verify blockchain integrity
- `GET /api/blockchain/block/{block_number}` - Get specific block

### Risk

- `GET /api/risk/calculate` - Calculate risk scores
- `GET /api/risk/parameters` - Get risk parameters

## Compliance Standards

The framework supports mapping to multiple compliance standards:

- **ISO 27001**: Information Security Management System
- **NIST SP 800-53**: Security and Privacy Controls for Information Systems
- **GDPR**: General Data Protection Regulation

## Running Tests

Run the test suite:

```bash
pytest tests/
```

## Security Features

1. **Tamper-Proof Evidence**: All evidence is hashed with SHA-256 and stored in a blockchain
2. **Agent Attestation**: Agents sign evidence with RSA digital signatures
3. **Chain Integrity**: Blockchain structure ensures any tampering is detectable
4. **Anomaly Detection**: ML-based detection of unusual compliance patterns

## Smart Contract Integration (Optional)

For production deployment, the local JSON ledger can be replaced with actual blockchain smart contracts. A sample Solidity contract is provided in `contracts/EvidenceVerifier.sol`.

## Configuration

### Compliance Rules

Compliance rules are defined in `app/services/compliance_engine.py`. Modify the `RULES` dictionary to add or change compliance checks.

### Risk Parameters

Risk parameters are defined in `app/services/risk_engine.py`. Modify the `RISK_PARAMS` dictionary to adjust probability and impact values.

## Troubleshooting

### Firewall/Antivirus Detection Issues

On Windows, some commands may require administrator privileges. Run the application as administrator if you encounter permission issues.

### Blockchain Ledger Issues

If the blockchain ledger becomes corrupted, delete `data/ledger.json` and restart the application. A new genesis block will be created automatically.

## Contributing

Contributions are welcome! Please follow these guidelines:

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Add tests for new functionality
5. Submit a pull request

## License

This project is provided as-is for educational and research purposes.

## Acknowledgments

This implementation is based on the research paper "Blockchain-Augmented Agentic GRC Framework" which proposes using blockchain technology to enhance the integrity and trustworthiness of automated compliance auditing systems.
