import streamlit as st
from detector import analyse_job
from company_checker import check_company

# ----------------------------------
# PAGE CONFIGURATION
# ----------------------------------

st.set_page_config(
    page_title="JobShield AI",
    page_icon="🛡️",
    layout="wide"
)

# ----------------------------------
# SESSION STATE
# ----------------------------------

if "analysis_history" not in st.session_state:
    st.session_state.analysis_history = []

# ----------------------------------
# MAIN HEADER
# ----------------------------------

st.title("🛡️ JobShield AI")
st.subheader("Detect. Analyse. Protect.")

st.write(
    "An AI-powered tool that analyses job descriptions "
    "and identifies potentially suspicious recruitment practices."
)

st.divider()

# ----------------------------------
# COMPANY INFORMATION
# ----------------------------------

st.header("🏢 Company Information")

company_name = st.text_input(
    "Company Name",
    placeholder="Enter company name"
)

company_website = st.text_input(
    "Company Website",
    placeholder="https://example.com"
)

recruiter_email = st.text_input(
    "Recruiter's Email",
    placeholder="recruiter@example.com"
)

st.divider()

# ----------------------------------
# JOB DESCRIPTION SCANNER
# ----------------------------------

st.header("🔍 Job Description Scanner")

job_description = st.text_area(
    "Paste the job description below:",
    height=220,
    placeholder="Paste a job advertisement here..."
)

if st.button("🔎 Analyse Job", type="primary"):

    if not job_description.strip():

        st.warning("Please enter a job description first.")

    elif len(job_description.split()) < 20:

        st.warning(
            "This text is too short. "
            "Please enter a complete job description."
        )

    elif not any(
        word in job_description.lower()
        for word in [
            "job", "position", "role", "responsibilities",
            "requirements", "qualifications", "experience",
            "skills", "hiring", "candidate", "salary",
            "employment", "vacancy", "recruitment"
        ]
    ):

        st.error(
            "This doesn't appear to be a job description. "
            "Please enter relevant job posting information."
        )

    else:

        # ----------------------------------
        # RUN FRAUD DETECTION
        # ----------------------------------

        result = analyse_job(job_description)

        # ----------------------------------
        # RUN COMPANY VERIFICATION
        # ----------------------------------

        company_result = check_company(
            company_website,
            recruiter_email
        )

        # ----------------------------------
        # SAVE ANALYSIS HISTORY
        # ----------------------------------

        st.session_state.analysis_history.append({

            "company_name": company_name,
            "company_website": company_website,
            "recruiter_email": recruiter_email,

            "job_description": job_description,
            "risk": result["risk"],
            "score": result["score"],
            "prediction": result["ml_prediction"],
            "fraud_probability": result["fraud_probability"],

            "company_warnings": company_result["warnings"]

        })

        st.divider()

        # ----------------------------------
        # RISK ASSESSMENT
        # ----------------------------------

        st.header("📊 Risk Assessment")

        col1, col2 = st.columns(2)

        with col1:
            st.metric(
                "Risk Score",
                f"{result['score']}/100"
            )

        with col2:
            st.metric(
                "Risk Level",
                result["risk"]
            )

        if result["risk"] == "HIGH":

            st.error("⚠️ High-risk indicators detected!")

        elif result["risk"] == "MEDIUM":

            st.warning("⚠️ Some suspicious indicators detected.")

        else:

            st.success("✅ No listed warning indicators detected.")

        st.divider()

        # ----------------------------------
        # MACHINE LEARNING ANALYSIS
        # ----------------------------------

        st.header("🤖 Machine Learning Analysis")

        ml_col1, ml_col2 = st.columns(2)

        with ml_col1:

            st.write("**ML Prediction**")
            st.info(result["ml_prediction"])

        with ml_col2:

            st.metric(
                "Estimated Fraud Probability",
                f"{result['fraud_probability']}%"
            )

        st.progress(
            min(
                max(int(result["fraud_probability"]), 0),
                100
            )
        )

        st.divider()

        # ----------------------------------
        # WARNING INDICATORS
        # ----------------------------------

        st.header("🚩 Job Description Warning Indicators")

        if result["warnings"]:

            for warning in result["warnings"]:
                st.warning(warning)

        else:

            st.success("No matching warning indicators found.")

        st.divider()

        # ----------------------------------
        # COMPANY VERIFICATION
        # ----------------------------------

        st.header("🏢 Company Verification")

        st.write("**Company Name:**", company_name or "Not provided")

        st.write(
            "**Website Domain:**",
            company_result["website_domain"] or "Not provided / Invalid"
        )

        st.write(
            "**Recruiter Email Domain:**",
            company_result["email_domain"] or "Not provided / Invalid"
        )

        if company_result["warnings"]:

            for warning in company_result["warnings"]:
                st.warning(warning)

        else:

            st.success("No company information warnings detected.")

        st.info(
            "Company verification currently checks website and email "
            "format and compares their domains. It does not confirm "
            "whether a company is genuine."
        )

        # ----------------------------------
        # DISCLAIMER
        # ----------------------------------

        st.divider()

        st.info(
            "Important: JobShield AI identifies potential warning signs. "
            "Its predictions are estimates, not proof of fraud. "
            "Always verify employers independently."
        )

# ----------------------------------
# ANALYSIS HISTORY
# ----------------------------------

st.divider()

st.header("📜 Analysis History")

if st.session_state.analysis_history:

    for index, item in enumerate(
        reversed(st.session_state.analysis_history),
        start=1
    ):

        with st.expander(f"Analysis {index}"):

            st.write("**Company Name:**", item["company_name"] or "Not provided")

            st.write("**Company Website:**", item["company_website"] or "Not provided")

            st.write("**Recruiter Email:**", item["recruiter_email"] or "Not provided")

            st.write("**Risk Level:**", item["risk"])

            st.write("**Risk Score:**", f"{item['score']}/100")

            st.write("**ML Prediction:**", item["prediction"])

            st.write(
                "**Fraud Probability:**",
                f"{item['fraud_probability']}%"
            )

            st.write("**Job Description:**")
            st.write(item["job_description"])

            st.write("**Company Warnings:**")

            if item.get("company_warnings", []):

                for warning in item["company_warnings"]:
                    st.warning(warning)

            else:

                st.write("No company information warnings.")

    if st.button("🗑️ Clear Analysis History"):

        st.session_state.analysis_history = []
        st.rerun()

else:

    st.info("No previous analyses available.")

# ----------------------------------
# FOOTER
# ----------------------------------

st.divider()

st.caption(
    "🛡️ JobShield AI | AI-Based Job Fraud Risk Assessment"
)