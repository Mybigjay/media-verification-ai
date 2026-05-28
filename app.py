import streamlit as st
from PIL import Image
import hashlib

from ela import ela_image
from metadata import extract_metadata
from platform_detector import detect_platform_source

# -------------------------------------------------
# 1. PAGE SETUP & DESIGN LAYOUT
# -------------------------------------------------
st.set_page_config(
    page_title="Image Media Verification Tool",
    page_icon="🛡️",
    layout="centered"  # Keeps elements bounded properly when zooming out
)

st.title("🛡️ Image Media Verification Tool")
st.write(
    "Analyze uploaded images for signs of tampering using Error Level Analysis (ELA), "
    "metadata inspection, and platform source detection."
)

MAX_FILE_SIZE = 10 * 1024 * 1024  # 10MB Limit

# -------------------------------------------------
# 2. SIDEBAR CONTROL PANEL
# -------------------------------------------------
with st.sidebar:
    st.header("⚙️ Forensic Parameters")
    st.caption("Fine-tune computational verification variables in real-time.")

    # Interactive quality tuning slider
    ela_quality = st.slider(
        "JPEG Recompression Quality Target",
        min_value=50,
        max_value=100,
        value=90,
        help="90 is the standard baseline for evaluating compression anomalies."
    )

    st.markdown("---")
    st.markdown("### System Status")
    st.success("🟢 Engine Status: Live")
    st.info("🧬 Forensic Pipeline: Active")

# -------------------------------------------------
# 3. IMAGE UPLOAD & VALIDATION LAYER
# -------------------------------------------------
uploaded_file = st.file_uploader("Upload an image for analysis", type=["jpg", "jpeg", "png"])

if uploaded_file is not None:
    if uploaded_file.size > MAX_FILE_SIZE:
        st.error("File size limit exceeded. Maximum allowed size is 10 MB.")
        st.stop()

    try:
        uploaded_file.seek(0)
        test_img = Image.open(uploaded_file)
        test_img.verify()

        uploaded_file.seek(0)
        image = Image.open(uploaded_file)
    except Exception:
        st.error("Invalid, corrupted, or unreadable image file format.")
        st.stop()

    # Calculate SHA-256 Hash and reset file pointer
    uploaded_file.seek(0)
    file_hash = hashlib.sha256(uploaded_file.read()).hexdigest()
    uploaded_file.seek(0)

    # -------------------------------------------------
    # 4. EXECUTION PIPELINES
    # -------------------------------------------------
    platform = detect_platform_source(uploaded_file.name)
    metadata = extract_metadata(uploaded_file)
    ela_result = ela_image(image, quality=ela_quality)  # Tied directly to sidebar slider

    # -------------------------------------------------
    # 5. DYNAMIC ANALYSIS CONTAINER
    # -------------------------------------------------
    # This wrapper groups and repaints your workspace smoothly during replacement
    with st.container():
        st.markdown("### 🔍 Verification Workspace")

        col1, col2 = st.columns(2)
        with col1:
            st.subheader("Original Image")
            st.image(image, use_container_width=True, caption=f"Filename: {uploaded_file.name}")
        with col2:
            st.subheader("Error Level Analysis (ELA)")
            if ela_result is not None:
                st.image(ela_result, use_container_width=True, caption=f"Compression Variances ({ela_quality}%)")
            else:
                st.error("Failed to generate ELA analysis for this image format.")

        st.markdown("---")

        meta_col1, meta_col2 = st.columns(2)
        with meta_col1:
            st.subheader("Platform Source Detection")
            st.write(f"Inferred Source: **{platform}**")

            if platform != "Unknown/Native" and len(metadata) == 0:
                st.info(f"ℹ️ Note: Metadata was likely stripped automatically by {platform} during upload.")
            elif len(metadata) == 0:
                st.warning("⚠️ Warning: Metadata is missing, but no social media export pattern was detected.")

        with meta_col2:
            st.subheader("File Hash Verification")
            st.write("**SHA-256 Hash Fingerprint:**")
            st.code(file_hash, language="text")

        st.markdown("---")

        # -------------------------------------------------
        # 6. RISK ASSESSMENT ENGINE
        # -------------------------------------------------
        st.subheader("Risk Assessment")

        score = 0
        analysis_findings = []

        if len(metadata) == 0:
            if platform != "Unknown/Native":
                score += 15
                analysis_findings.append(f"Expected metadata removal due to social media transit via {platform}.")
            else:
                score += 60
                analysis_findings.append("Missing camera metadata without an identified social media export pattern.")
        else:
            analysis_findings.append("Original device metadata headers successfully parsed.")

        if score <= 15:
            verdict = "🟢 Likely Authentic (Standard Platform File)"
            st.success(f"### Risk Score: {score}/100 | Verdict: {verdict}")
        elif score <= 40:
            verdict = "🟡 Suspicious Metadata Footprint"
            st.warning(f"### Risk Score: {score}/100 | Verdict: {verdict}")
        else:
            verdict = "🔴 High Risk / Missing Provenance"
            st.error(f"### Risk Score: {score}/100 | Verdict: {verdict}")

        st.write("**Analysis Findings:**")
        for finding in analysis_findings:
            st.write(f"* {finding}")

        st.markdown("---")

        # -------------------------------------------------
        # 7. RAW METADATA INSPECTOR
        # -------------------------------------------------
        st.subheader("Metadata Details")
        if metadata:
            st.json(metadata)
        else:
            st.write("No embedded metadata properties found.")

        st.markdown("---")
        st.caption(
            "Forensic media analysis utility built using Streamlit, Pillow, OpenCV, and EXIF processing engines.")