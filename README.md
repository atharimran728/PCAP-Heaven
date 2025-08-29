# PCAP Lab Dataset Catalog

A **reusable, auditable catalog** of PCAP lab datasets (with metadata + cryptographic hashes) for cybersecurity training, SOC labs, research, and incident response practice. This repository makes it easy to organize, verify, and share packet captures in a professional way.

---

## 🎯 Goals
- Provide a single **CSV catalog** (`datasets.csv`) with metadata + hashes for all PCAPs.
- Ensure **integrity** of datasets using multiple cryptographic hashes (MD5, SHA1, SHA256, SHA512, CRC32).
- Support **automation & CI** to verify PCAPs have not been tampered with.
- Document **privacy & anonymization** for responsible dataset publishing.
- Enable SOC analysts, students, and researchers to **reuse datasets easily**.

---

## 📂 Repository Layout
```
pcap-dataset-catalog/
├─ README.md               # project overview
├─ datasets.csv            # canonical metadata + checksums
├─ pcaps/                  # (optional) local PCAP files (use Git LFS or external storage)
├─ scripts/
│  ├─ generate_hashes.py   # compute hashes for files in pcaps/
│  └─ verify_hashes.py     # verify hashes from datasets.csv
├─ .github/
│  └─ workflows/verify.yml # GitHub Action for automatic verification
├─ CONTRIBUTING.md         # how to contribute new datasets
└─ LICENSE                 # license file (MIT)
```

---

## 🚀 Quickstart

### 1. Clone the repo
```bash
git clone https://github.com/<your-username>/pcap-dataset-catalog.git
cd pcap-dataset-catalog
```

### 2. Add PCAPs
- Place `.pcap` files inside `pcaps/`
- Or, if files are too large/private, host them externally (S3, Zenodo, etc.) and only include their metadata + hashes in `datasets.csv`.

### 3. Generate catalog with hashes
```bash
python3 scripts/generate_hashes.py --pcap-dir pcaps --out datasets.csv
```

### 4. Verify integrity
```bash
python3 scripts/verify_hashes.py --catalog datasets.csv --pcap-dir pcaps
```

---

## 📑 datasets.csv Schema
Each row represents one dataset. Columns include:

| Field | Description |
|-------|-------------|
| **id** | Unique dataset ID |
| **filename** | File name in `pcaps/` or canonical URL |
| **description** | Short description of capture scenario |
| **source_url** | Dataset source or lab link |
| **capture_date** | ISO 8601 timestamp of capture |
| **pcap_size_bytes** | File size in bytes |
| **md5/sha1/sha256/sha512** | Hashes for file verification |
| **crc32** | Quick checksum |
| **tags** | Keywords (e.g., `dns,exfiltration,malware`) |
| **privacy_level** | `public`, `restricted`, `private` |
| **anonymized** | `yes`/`no` |
| **anonymization_notes** | Description of redaction steps |
| **notes** | Context about the scenario |

Example row:
```csv
1,lab-http-exfil-2025-07-01.pcap,"HTTP exfiltration simulated lab, host → public server","https://example.com/lab1",2025-07-01T10:15:00Z,123456,3b8e8e...,a94a8f...,9b74c9...,cf23df...,"http,exfiltration,lab","public","yes","redacted IPs","1a2b3c4d","Captured in controlled lab"
```

---

## 🔒 Ethics & Privacy
- Always **sanitize** captures before sharing (remove PII, redact internal IPs, strip sensitive payloads).
- Document redaction in `anonymization_notes`.
- If full sanitization is not possible, mark dataset as `restricted` or `private` and only publish metadata.

---

## 🤖 Automation (GitHub Actions)
This repo includes a GitHub Action (`.github/workflows/verify.yml`) to automatically verify hashes whenever PCAPs or the catalog are updated. This ensures dataset integrity across contributions.

---

## 📚 Dataset Categories (Examples)
- **HTTP Exfiltration** — data theft over HTTP sessions
- **Brute-force Attacks** — SSH/FTP login attempts
- **Malware Traffic** — C&C communication, beaconing
- **DNS Tunneling** — covert exfiltration via DNS queries
- **ICMP/Other Tunnels** — hidden channels via ICMP or other protocols
- **Mixed Lab Scenarios** — forensic exercises, red vs blue team captures

(See external sources like [malware-traffic-analysis.net](https://www.malware-traffic-analysis.net/), [CIC IDS datasets](https://www.unb.ca/cic/datasets/), [Contagio Malware Dump](https://github.com/thongsia/Public-Pcaps), and [Netresec’s PCAP list](https://www.netresec.com/?page=PcapFiles)).

---

## 🤝 Contributing
Want to add new PCAP datasets?
1. Add your `.pcap` file (or link) to `pcaps/`.
2. Run `scripts/generate_hashes.py` to update `datasets.csv`.
3. Fill in `description`, `tags`, and `privacy_level`.
4. Open a Pull Request.

See [CONTRIBUTING.md](CONTRIBUTING.md) for full details.

---

## 📜 License
MIT License — see [LICENSE](LICENSE).

---

## 🌟 Future Ideas
- GPG-signed `datasets.csv` for authenticity
- Provenance metadata (`provenance/<id>.yml`) with capture environment details
- HTML index generator for GitHub Pages
- JSON/JSON-LD export for machine-readable dataset catalogs

---

### ⚡ TL;DR
This repo = **a clean, professional catalog of PCAP lab files** with metadata + verification.  
Perfect for SOC analysts, researchers, and students who need trustworthy packet capture datasets.

