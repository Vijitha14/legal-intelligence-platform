from utils.pdf_reader import extract_pdf_text
import streamlit as st

st.set_page_config(
    page_title="Agentic Legal Intelligence Platform",
    page_icon="⚖️",
    layout="wide"
)

st.title("⚖️ Agentic Legal Intelligence Platform")

st.markdown("Upload evidence and analyze legal disputes using AI.")

# Case Description
case_text = st.text_area(
    "Describe the legal dispute",
    height=200
)

# Evidence Upload
uploaded_file = st.file_uploader(
    "Upload Evidence",
    type=["pdf", "png", "jpg", "jpeg"]
)

# Analyze Button
if st.button("Analyze Case"):

    st.success("Processing...")

    st.subheader("Case Description")
    st.write(case_text)

    if uploaded_file:

        st.subheader("Uploaded File")
        st.write(uploaded_file.name)

        if uploaded_file.type == "application/pdf":

            pdf_text = extract_pdf_text(uploaded_file)

            st.subheader("Extracted PDF Text")

            st.text_area(
                "PDF Content",
                pdf_text,
                height=300
            )
            st.subheader("Extracted Facts")
            st.markdown("""
                        - Party A: Tenant
                        - Party B: Landlord
                        - Amount: ₹20,000
                        - Event: Deposit dispute
                        """)
            st.subheader("Timeline")
            st.markdown("""
                        - 10 Jan 2026 - Deposit Paid
                        - 15 Mar 2026 - Property Vacated
                        - 20 Mar 2026 - Refund Requested
                        """)
            st.subheader("Legal Analysis")
            st.markdown("""
                        ### Strengths
                        # ✅ Payment proof available
                        # ### Weaknesses
                        # ⚠ Limited written communication

                        # ### Recommendation
                        # Send legal notice before initiating proceedings.
                        """)
    