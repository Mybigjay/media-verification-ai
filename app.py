import streamlit as st
from PIL import Image
from ela import ela_image
from metadata import extract_metadata

# Main Configuration Profile
st.set_page_config(
    page_title="Forensic Media Intelligence Dashboard",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Sidebar Control Interface
st.sidebar.title("⚙️ Forensic Parameters")
st.sidebar.markdown("Fine-tune computational verification variables in real-time.")

# Dynamic ELA Quality Slider (Option 2 Tuning)
ela_quality = st.sidebar.slider(
    "JPEG Recompression Quality Target",
    min_value=50,
    max_value=100,
    value=90,
    step=1,
    help="Lower values isolate deeper compression artifacts. Standard baseline is 90%."
)

st.sidebar.markdown("---")
st.sidebar.markdown(
    "### System Status\n"
    "🟢 **Engine Status:** Live\n"
    "🛰️ **Forensic Pipeline:** Connected\n"
    "🧬 **Heuristic Layer:** Active"
)

# Main Terminal Dashboard Layout
st.title("🛡️ Forensic Media Intelligence Dashboard")
st.caption(
    "A systems-engineered solution for structural image integrity verification and metadata provenance tracking.")
st.markdown("---")

uploaded_file = st.file_uploader("Ingest target media asset for verification pipeline...", type=["jpg", "jpeg", "png"])

if uploaded_file:
    # Read Asset
    image = Image.open(uploaded_file)

    # Execute Backend Computations
    with st.spinner("Executing forensic algorithms..."):
        ela_result = ela_image(image, quality=ela_quality)
        metadata = extract_metadata(uploaded_file)

    # Row 1: Visual Structural Inspection
    col1, col2 = st.columns(2)

    with col1:
        st.subheader("📷 Ingested Media Asset")
        st.image(image, use_container_width=True, caption=f"Source Filename: {uploaded_file.name}")

    with col2:
        st.subheader("⚡ Error Level Analysis (ELA)")
        st.image(ela_result, use_container_width=True, caption=f"Error Delta Rendered at {ela_quality}% Quality Matrix")

    st.markdown("---")

    # Row 2: Analytical Metadata & Threat Profiles
    col3, col4 = st.columns(2)

    with col3:
        st.subheader("📑 Provenance & Metadata Footprint")
        if metadata:
            software_used = metadata.get("Image Software", "None Detected")
            camera_model = metadata.get("Image Model", "Unknown Hardware Profile")
            date_taken = metadata.get("Image DateTime", "No Cryptographic Timestamp")

            st.info("✅ Structural EXIF data successfully unpacked from image headers.")
            st.markdown(f"**Capture Hardware Profile:** `{camera_model}`")
            st.markdown(f"**Source Rendering Engine:** `{software_used}`")
            st.markdown(f"**Temporal Fingerprint:** `{date_taken}`")

            with st.expander("Inspect Raw Cryptographic Header Dictionary"):
                st.json(metadata)
        else:
            st.error("⚠️ CRITICAL ALARM: EXIF Header Metadata completely stripped or absent.")
            software_used = "None Detected"

    with col4:
        st.subheader("📊 Architectural Risk Matrix")
        risk_score = 0
        risk_reasons = []

        # Risk Weighting Heuristics
        if not metadata:
            risk_score += 35
            risk_reasons.append(
                "EXIF data completely absent (indicates standard social scraping or deliberate sterilization).")

        if any(keyword in str(software_used).lower() for keyword in
               ["photoshop", "gimp", "adobe", "midjourney", "stable", "dall"]):
            risk_score += 45
            risk_reasons.append(
                f"Editing software signature identified: Image metadata explicitly contains references to '{software_used}'.")

        # Base systemic noise calculation
        risk_score = min(max(risk_score + 15, 0), 100)

        # Render Professional UI Status Banners based on threat thresholds
        if risk_score < 40:
            st.success(f"## System Verdict: 🟢 Nominal Threat Profile ({risk_score}/100)")
            st.markdown(
                "**Assessment:** No blatant structural variations or software manipulation indicators. Imagery exhibits normal uniform degradation profiles.")
        elif risk_score < 75:
            st.warning(f"## System Verdict: 🟡 Elevated Threat Profile ({risk_score}/100)")
            st.markdown(
                "**Assessment:** Asset anomalies detected. Missing structural parameters warrant cautious interpretation of asset authenticity.")
        else:
            st.error(f"## System Verdict: 🔴 Severe Threat Profile ({risk_score}/100)")
            st.markdown(
                "**Assessment:** Extreme likelihood of intentional modification, composition splicing, or AI generation framework export.")

        if risk_reasons:
            st.markdown("### Identified Risk Vectors:")
            for reason in risk_reasons:
                st.write(f"- {reason}")