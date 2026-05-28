# 🛡️ Forensic Media Intelligence Dashboard

An advanced, systems-engineered Python desktop utility designed to combat crisis-zone misinformation by auditing deep-level image compression variances and structural cryptographic metadata footprints.

## 🚀 Architectural Overview
During catastrophic events, environmental infrastructure imagery is frequently manipulated, synthetic, or reused out of context. This system provides a layered validation environment combining:
1. **Error Level Analysis (ELA Engine):** Resaves assets along a controlled, non-linear JPEG compression curve matrix ($90\%$ default baseline) to measure the absolute spatial pixel delta. Areas with different compression histories glow under scaling contrast, revealing intentional localized edits, AI edge generation, or composite splicing.
2. **EXIF Provenance Auditor:** Unpacks lower-level file headers via cryptographic dictionary extractions to cross-verify capture hardware metadata footprints, source render engines, and original temporal timestamps.
3. **Heuristic Risk Engine:** Programmatic weighting logic that processes file structural integrity scores out of 100 to issue security assessment verdicts.

## 💻 Tech Stack
* **Core Systems Architecture:** Python 3.12+
* **Visualization Layer:** Streamlit Framework (Production-grade asynchronous UI rendering)
* **Image Matrix Processing:** Pillow (PIL Core) & OpenCV-Python
* **Low-Level Header Parser:** ExifRead Metadata Engine

## ⚙️ Deployment Instructions

### Prerequisites
Ensure your terminal environment has access to the standard Anaconda package distribution.

```bash
# Initialize isolated project environment context
conda create -n media-ai python=3.12 -y
conda activate media-ai

# Ingest required open-source operational dependencies
pip install streamlit exifread pillow opencv-python numpy