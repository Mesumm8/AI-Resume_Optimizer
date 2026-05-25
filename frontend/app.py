import streamlit as st
import requests

st.set_page_config(page_title = "AI Resume Optimizer", page_icon = "💼", layout = "wide")

st.title("💼 AI Resume & ATS Optimization System")
st.write("Optimize your technical profile against any target role using standard REST API microservices.")

col1, col2 = st.columns(2)

with col1:
    st.subheader("📝 Your Profile Content")
    resume_input = st.text_area("Paste your current resume details here:", height=300, placeholder="Software Engineer... Proficient in Python, Java...")

with col2:
    st.subheader("🎯 Target Job Specification")
    job_input = st.text_area("Paste target job listing text here:", height=300,
                                 placeholder="We are looking for a software developer experienced in building APIs...")

st.markdown("-----")

if st.button("🚀 Analyze Profile Alignment", use_container_width=True):
    if not resume_input or not job_input:
        st.warning("Please ensure both content matrix input spaces are populated")
    else:
        with st.spinner("Transmitting data to RESTful processing nodes..."):
            try:
                api_url = "http://127.0.0.1:8000/api/v1/optimize"
                payload = {
                    "resume_text" : resume_input,
                    "job_description" : job_input
                }

                response = requests.post(api_url, json=payload)

                if response.status_code == 200:
                    result = response.json()

                    st.success("Analysis Complete! Data packets retrieved successfully.")

                    st.header("📊 Evaluation Matrix Analytics")

                    score = result["ats_match_score"]
                    st.metric(label="ATS match rating", value = f"{score}%")
                    st.progress(score / 100)

                    st.markdown("🔍 Missing Critical Keywords")
                    st.info(result["missing_skills"])

                    st.markdown("### 🛠️ Strategic Coach Adjustment Advice")
                    st.write(result["structural_adjustment"])
                else:
                    st.error(f"Backend Server returned an issue code: {response.status_code}")
                    
            except requests.exceptions.ConnectionError:
                st.error("Connection Refused. Ensure your FastAPI web service engine is executing on port 8000.")