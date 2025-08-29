# PCAP Lab Dataset Catalog

A **reusable, auditable catalog** of PCAP lab datasets (with metadata + cryptographic hashes) for cybersecurity training, SOC labs, research, and incident response practice. This repository makes it easy to organize, verify, and share packet captures in a professional way.

---

## 🎯 Goals
- Provide a single **CSV catalog** (`datasets.csv`) with metadata + hashes for all PCAPs.
- Ensure **integrity** of datasets using multiple cryptographic hashes (MD5, SHA1, SHA256, SHA512, CRC32).

---

## 📂 Repository Layout
```
pcap-heaven/
├─ README.md               # project overview
├─ pcap-heaven-metadata.csv            # canonical metadata + checksums
├─ pcaps/                  # (optional) local PCAP files (use Git LFS or external storage)
├─ hasher.py   # compute hashes for files in pcaps/
├─ verfieir.py     # verify hashes from datasets.csv
├─ file_hashes.csv  # hashes of all PCAPs
```

---

## 🚀 Quickstart

### 1. Clone the repo
```bash
git clone https://github.com/<your-username>/pcap-heaven.git
cd pcap-heaven
```

### 2. Add PCAPs
- Place `.pcap` files inside `pcaps/`

### 3. Generate catalog with hashes
```bash
python3 scripts/hasher.py --pcap-dir pcaps --out datasets.csv
```

### 4. Verify integrity
```bash
python3 scripts/verfieir.py --catalog file_hashes.csv --pcap-dir pcaps
```

---

## 📑 datasets.csv Schema
Each row represents one dataset. Columns include:

| Field                       | Description                                                                                                                  |
| --------------------------- | ---------------------------------------------------------------------------------------------------------------------------- |
| **File Name**               | Name of the PCAP file (e.g., `http_exfiltration.pcap`)                                                                       |
| **Category**                | Broad attack/traffic type (e.g., `Malware`, `Brute Force`, `Exfiltration`, `Normal`)                                         |
| **Technique / Description** | Specific technique or short scenario description (e.g., `HTTP data exfiltration via POST`, `SSH brute-force login attempts`) |
| **Date Added**              | When the dataset was included in the catalog (ISO 8601 format: `YYYY-MM-DD`)                                                 |
| **Tags**                    | Comma-separated keywords (e.g., `http,exfiltration,apt,lab`)                                                                 |
| **SHA256**                  | Cryptographic hash for file integrity verification                                                                           |


Example row:
```csv
Command and Control\C2_Foudre_Backdoor_DGA.pcapng,Command and Control,Foudre backdoor using DGA C2 traffic,2025-08-29,dga,08cc76efbbeeb1eed155964622dcdf512dff166bb0a9fe55ddbc8e18434a2138
```

### ⚡ TL;DR
This repo = **a clean, professional catalog of PCAP lab files** with metadata + verification.  
Perfect for SOC analysts, researchers, and students who need trustworthy packet capture datasets.

