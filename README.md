# 🛡️ Image Media Verification Tool

## 📝 Overview
An image verification pipeline designed to analyze uploaded files for signs of editing, metadata removal, and social media distribution patterns.

## ✨ Features
- **🔬 In-Memory Error Level Analysis (ELA):** Highlights recompression anomalies safely in memory without disk-write overhead.
- **🔍 Platform Source Inference:** Detects file naming conventions corresponding to major platforms (WhatsApp, LinkedIn, TikTok, etc.).
- **🧬 File Hash Verification:** Calculates SHA-256 cryptographic hashes for tracking asset integrity.
- **📊 Deterministic Risk Scoring:** Scores risk transparently based on explicit file attributes.

## 📁 Project Structure
```text
media-verification-ai/
│
├── 📄 app.py                  # Streamlit UI & Application Core
├── 🧪 ela.py                  # Error Level Analysis Logic
├── ⚙️ metadata.py             # EXIF Extraction Module
├── 🧩 platform_detector.py    # Filename Pattern Matching Utility
├── 📋 requirements.txt        # Project Dependencies Manifest
└── 📘 README.md               # Tool Documentation