
import streamlit as st
import pandas as pd
import plotly.express as px
import json

from datetime import datetime

from utils.image_processor import process_image
from utils.text_processor import process_text
from utils.multimodal_engine import generate_multimodal_report
from utils.report_generator import generate_pdf


# ==========================================
# 1. PAGE CONFIGURATION
# ==========================================

st.set_page_config(
    page_title="MedVision AI 4.0",
    page_icon="🏥",
    layout="wide",
    initial_sidebar_state="expanded"
)


# ==========================================
# 2. CUSTOM CSS
# ==========================================

st.markdown("""
<style>

.stApp {
    background-color: #F4F7FB;
    color: #172B4D;
}

[data-testid="stHeader"] {
    background-color: #F4F7FB;
}

[data-testid="stSidebar"] {
    background-color: #E8F0FA;
}

[data-testid="stSidebar"] * {
    color: #17365D !important;
}

h1, h2, h3 {
    color: #145DA0 !important;
}

p, label, span {
    color: #263B55;
}

[data-testid="stMetric"] {
    background-color: #FFFFFF;
    border: 1px solid #DCE5F0;
    padding: 18px;
    border-radius: 12px;
}

[data-testid="stMetricValue"] {
    color: #145DA0;
}

.stButton > button {
    background-color: #145DA0;
    color: white !important;
    border-radius: 9px;
    border: none;
    min-height: 45px;
    font-weight: bold;
    width: 100%;
}

.stButton > button:hover {
    background-color: #0B3D70;
    color: white !important;
}

.stDownloadButton > button {
    background-color: #198754;
    color: white !important;
    border-radius: 8px;
    width: 100%;
}

div[data-testid="stFileUploader"] {
    background-color: white;
    border-radius: 10px;
    padding: 10px;
}

div[data-testid="stTextArea"] textarea {
    background-color: white;
    color: #172B4D;
}

hr {
    border-color: #DCE5F0;
}

</style>
""", unsafe_allow_html=True)


# ==========================================
# 3. SESSION STATE
# ==========================================

if "history" not in st.session_state:
    st.session_state.history = []

if "latest_report" not in st.session_state:
    st.session_state.latest_report = None


# ==========================================
# 4. HEADER
# ==========================================

st.title("🏥 MedVision AI 4.0")

st.subheader(
    "Multimodal Medical Intelligence Platform"
)

st.markdown(
    "An educational platform for image processing, "
    "text analytics and multimodal information integration."
)

st.warning(
    "Educational demonstration only. "
    "This application does not diagnose diseases, "
    "interpret medical findings or recommend treatment. "
    "Use synthetic, non-identifiable sample data."
)

st.divider()


# ==========================================
# 5. SIDEBAR NAVIGATION
# ==========================================

st.sidebar.title("🏥 MedVision AI")

st.sidebar.caption("Version 4.0")

st.sidebar.divider()

page = st.sidebar.radio(
    "MAIN MENU",
    [
        "Dashboard",
        "Multimodal Analysis",
        "Analytics",
        "Analysis History",
        "About Project"
    ]
)

st.sidebar.divider()

st.sidebar.success("System Status: Ready")

st.sidebar.markdown("""
### Technology Stack

- Python
- Streamlit
- NumPy
- Pandas
- Pillow
- Plotly
- ReportLab
""")

st.sidebar.divider()

st.sidebar.caption(
    "MedVision AI 4.0 | Educational Prototype"
)


# ==========================================
# 6. HELPER FUNCTION
# ==========================================

def make_json_safe(report):

    safe_report = {
        "project": report["project"],
        "timestamp": report["timestamp"],
        "image_analysis": None,
        "text_analysis": report["text_analysis"],
        "integration": report["integration"],
        "disclaimer": report["disclaimer"]
    }

    image = report.get("image_analysis")

    if image:

        safe_report["image_analysis"] = {
            key: value
            for key, value in image.items()
            if key != "preview"
        }

    return safe_report


# ==========================================
# 7. DASHBOARD
# ==========================================

if page == "Dashboard":

    st.header("📊 Project Dashboard")

    total = len(st.session_state.history)

    multimodal_count = sum(
        1 for item in st.session_state.history
        if item["mode"] == "Multimodal"
    )

    col1, col2, col3, col4 = st.columns(4)

    col1.metric(
        "Total Analyses",
        total
    )

    col2.metric(
        "Multimodal Sessions",
        multimodal_count
    )

    col3.metric(
        "Project Version",
        "4.0"
    )

    col4.metric(
        "System Status",
        "Active"
    )

    st.divider()

    st.subheader("🚀 Platform Features")

    col1, col2 = st.columns(2)

    with col1:

        st.info("""
        ### 🖼️ Image Intelligence

        - Image upload
        - Image dimensions
        - Brightness measurement
        - Contrast measurement
        - Image preview
        """)

        st.info("""
        ### 📝 Text Intelligence

        - Word counting
        - Sentence counting
        - Character analysis
        - Keyword frequency
        """)

    with col2:

        st.info("""
        ### 🔗 Multimodal Engine

        - Image processing
        - Text processing
        - Integrated results
        - Structured information
        """)

        st.info("""
        ### 📄 Report Generation

        - PDF reports
        - JSON reports
        - Session history
        - Interactive analytics
        """)

    st.divider()

    st.subheader("Getting Started")

    st.write(
        "Select Multimodal Analysis from the sidebar "
        "to upload a demonstration image and enter text."
    )

    if st.button("Start Analysis"):

        st.session_state.go_to_analysis = True
        st.rerun()


# ==========================================
# 8. MULTIMODAL ANALYSIS
# ==========================================

elif page == "Multimodal Analysis":

    st.header("🔬 Multimodal Analysis Center")

    st.write(
        "Upload an image and enter sample text "
        "to process both information types."
    )

    st.divider()

    col1, col2 = st.columns(2)

    with col1:

        st.subheader("🖼️ Image Upload")

        uploaded_file = st.file_uploader(
            "Choose an image",
            type=["png", "jpg", "jpeg"],
            key="medical_image"
        )

    with col2:

        st.subheader("📝 Text Input")

        user_text = st.text_area(
            "Enter demonstration text",
            height=180,
            placeholder="Enter sample text here..."
        )

    if uploaded_file:

        st.image(
            uploaded_file,
            caption="Selected demonstration image",
            width=350
        )

    st.divider()

    if st.button(
        "🚀 Run Multimodal Analysis",
        key="run_analysis"
    ):

        if uploaded_file is None and not user_text.strip():

            st.error(
                "Please upload an image or enter text."
            )

        else:

            image_result = None
            text_result = None

            with st.spinner("Processing information..."):

                try:

                    if uploaded_file is not None:

                        image_result = process_image(
                            uploaded_file
                        )

                    if user_text.strip():

                        text_result = process_text(
                            user_text
                        )

                    if (
                        uploaded_file is not None
                        and image_result is None
                    ):

                        raise ValueError(
                            "Image processing was unsuccessful."
                        )

                    if (
                        user_text.strip()
                        and text_result is None
                    ):

                        raise ValueError(
                            "Text processing was unsuccessful."
                        )

                    report = generate_multimodal_report(
                        image_result,
                        text_result
                    )

                    st.session_state.latest_report = report

                    st.session_state.history.append({
                        "timestamp": report["timestamp"],
                        "mode": report["integration"]["processing_mode"],
                        "image": image_result is not None,
                        "text": text_result is not None
                    })

                    st.success(
                        "Analysis completed successfully!"
                    )

                except Exception as error:

                    st.error(
                        f"Processing Error: {error}"
                    )

    # ======================================
    # DISPLAY RESULTS
    # ======================================

    report = st.session_state.latest_report

    if report is not None:

        st.divider()

        st.header("📈 Analysis Results")

        image = report.get("image_analysis")

        text = report.get("text_analysis")

        col1, col2, col3 = st.columns(3)

        col1.metric(
            "Processing Mode",
            report["integration"]["processing_mode"]
        )

        col2.metric(
            "Image Status",
            "Available" if image else "Not Provided"
        )

        col3.metric(
            "Text Status",
            "Available" if text else "Not Provided"
        )

        # IMAGE RESULTS

        if image:

            st.divider()

            st.subheader("🖼️ Image Intelligence Results")

            st.image(
                image["preview"],
                caption="Processed demonstration image",
                width=450
            )

            a, b, c = st.columns(3)

            a.metric(
                "Image Width",
                image["width"]
            )

            b.metric(
                "Image Height",
                image["height"]
            )

            c.metric(
                "Image Format",
                str(image["format"])
            )

            image_data = pd.DataFrame({
                "Measurement": [
                    "Brightness",
                    "Contrast",
                    "Aspect Ratio",
                    "File Size (KB)",
                    "Minimum Intensity",
                    "Maximum Intensity"
                ],
                "Value": [
                    image["brightness"],
                    image["contrast"],
                    image["aspect_ratio"],
                    image["file_size_kb"],
                    image["minimum_intensity"],
                    image["maximum_intensity"]
                ]
            })

            st.dataframe(
                image_data,
                use_container_width=True,
                hide_index=True
            )

            st.caption(
                "These measurements describe image properties, "
                "not medical findings."
            )

        # TEXT RESULTS

        if text:

            st.divider()

            st.subheader("📝 Text Intelligence Results")

            a, b, c = st.columns(3)

            a.metric(
                "Word Count",
                text["word_count"]
            )

            b.metric(
                "Sentence Count",
                text["sentence_count"]
            )

            c.metric(
                "Character Count",
                text["character_count"]
            )

            st.write(
                "Average Word Length:",
                text["average_word_length"]
            )

            common_words = text["common_words"]

            if common_words:

                frequency_df = pd.DataFrame(
                    common_words
                )

                fig = px.bar(
                    frequency_df,
                    x="word",
                    y="count",
                    title="Word Frequency Analysis",
                    color="count",
                    labels={
                        "word": "Word",
                        "count": "Frequency"
                    }
                )

                st.plotly_chart(
                    fig,
                    use_container_width=True
                )

        # INTEGRATED REPORT

        st.divider()

        st.subheader("🔗 Integrated Information Report")

        safe_report = make_json_safe(report)

        st.json(safe_report)

        # DOWNLOAD

        st.subheader("📥 Download Reports")

        col1, col2 = st.columns(2)

        with col1:

            st.download_button(
                label="📄 Download JSON Report",
                data=json.dumps(
                    safe_report,
                    indent=4
                ),
                file_name="MedVision_Report.json",
                mime="application/json"
            )

        with col2:

            try:

                pdf_data = generate_pdf(safe_report)

                st.download_button(
                    label="📕 Download PDF Report",
                    data=pdf_data,
                    file_name="MedVision_Report.pdf",
                    mime="application/pdf"
                )

            except Exception as error:

                st.error(
                    f"PDF generation error: {error}"
                )


# ==========================================
# 9. ANALYTICS
# ==========================================

elif page == "Analytics":

    st.header("📊 Analytics Dashboard")

    history = st.session_state.history

    if not history:

        st.info(
            "No analysis records available. "
            "Run an analysis first."
        )

    else:

        df = pd.DataFrame(history)

        col1, col2 = st.columns(2)

        col1.metric(
            "Total Sessions",
            len(df)
        )

        col2.metric(
            "Multimodal Sessions",
            int(
                (df["mode"] == "Multimodal").sum()
            )
        )

        st.divider()

        mode_data = (
            df["mode"]
            .value_counts()
            .reset_index()
        )

        mode_data.columns = [
            "Processing Mode",
            "Count"
        ]

        fig = px.pie(
            mode_data,
            names="Processing Mode",
            values="Count",
            title="Processing Mode Distribution"
        )

        st.plotly_chart(
            fig,
            use_container_width=True
        )

        st.subheader("Analysis Records")

        st.dataframe(
            df,
            use_container_width=True,
            hide_index=True
        )


# ==========================================
# 10. ANALYSIS HISTORY
# ==========================================

elif page == "Analysis History":

    st.header("📚 Analysis History")

    history = st.session_state.history

    if history:

        df = pd.DataFrame(history)

        st.dataframe(
            df,
            use_container_width=True,
            hide_index=True
        )

        st.download_button(
            "Download History CSV",
            data=df.to_csv(index=False),
            file_name="MedVision_History.csv",
            mime="text/csv"
        )

        if st.button("Clear Session History"):

            st.session_state.history = []

            st.session_state.latest_report = None

            st.rerun()

    else:

        st.info(
            "No previous analysis sessions available."
        )


# ==========================================
# 11. ABOUT PROJECT
# ==========================================

elif page == "About Project":

    st.header("ℹ️ About MedVision AI")

    st.subheader(
        "Multimodal Medical Intelligence Platform"
    )

    st.write("""
    MedVision AI 4.0 is an educational software
    project developed using Python.

    It demonstrates image processing, text analysis,
    information integration and automated reporting.
    """)

    st.divider()

    st.subheader("Technologies Used")

    technologies = [
        "Python",
        "Streamlit",
        "NumPy",
        "Pandas",
        "Pillow",
        "Plotly",
        "ReportLab"
    ]

    for technology in technologies:

        st.write("✅", technology)

    st.divider()

    st.subheader("Project Objectives")

    st.write("""
    1. Process image information.
    2. Analyze text information.
    3. Combine image and text results.
    4. Visualize technical measurements.
    5. Generate downloadable reports.
    6. Demonstrate an interactive AI-oriented platform.
    """)

    st.warning(
        "This is not a clinically validated AI system. "
        "It does not diagnose or recommend treatment."
    )


# ==========================================
# 12. FOOTER
# ==========================================

st.divider()

st.markdown(
    "<center>MedVision AI 4.0 | "
    "Multimodal Intelligence Platform</center>",
    unsafe_allow_html=True
)
