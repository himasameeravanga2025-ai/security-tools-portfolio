# Security Tools Portfolio

## Overview

* Python-based command-line security tools
* Covers authentication, threat detection, and malware analysis
* Demonstrates secure coding and incident response techniques

---

## Repository Structure

* auth_system.py → Secure authentication tool

* siem_lite.py → Log analysis (SIEM Lite)

* malware_scanner.py → Malware & forensic tool

* requirements.txt → Dependencies

* README.md → Documentation

* data/ → Contains auth.log

* output/ → Stores flagged_ips.json

* quarantine_vault/ → Stores isolated malicious files

---

## Requirements

* Python 3.x
* Install dependencies:

```
pip install -r requirements.txt
```

---

## Tool 1: Secure Authentication

### Features

* PBKDF2 hashing with SHA-256
* Random 16-byte salt
* Password complexity enforcement (12+ chars, number, symbol)
* Brute-force protection (2-second delay)
* No plaintext password storage

### Run

```
python auth_system.py
```

---

## Tool 2: SIEM Lite

### Features

* Parses Linux auth.log
* Extracts IPs using regex
* Detects repeated failed login attempts
* Dynamic threshold via command line
* Exports results to JSON

### Run

```
python siem_lite.py data/auth.log 5
```

### Output

* output/flagged_ips.json

---

## Tool 3: Malware Scanner & Forensics

### Features

* SHA-256 hashing (chunk-based reading)
* Signature-based malware detection
* File quarantine using shutil
* EXIF metadata extraction (GPS)
* Recursive directory scanning

### Run

```
python malware_scanner.py
```

---

## Security Notes

* Tools are for educational use only
* No file execution during analysis
* Safe handling of suspicious files
* Demonstrates defensive security practices

---

## Author

* Cybersecurity Assignment Submission

---
