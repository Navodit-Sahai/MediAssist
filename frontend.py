import streamlit as st
from PIL import Image

st.set_page_config(page_title="MediAssist Pro", layout="wide")

# Inline CSS injection with enhanced animation and typography
st.markdown("""
<link href="https://fonts.googleapis.com/css2?family=Poppins:wght@300;400;600&display=swap" rel="stylesheet">
<style>
body {
  background-image: url('https://cdn.pixabay.com/photo/2017/02/01/22/02/medical-2037602_1280.jpg');
  background-size: cover;
  background-attachment: fixed;
  background-repeat: no-repeat;
  background-position: center;
  font-family: 'Poppins', sans-serif;
  color: #f5f5f5;
  animation: fadeIn 2s ease-in-out;
}

@keyframes fadeIn {
  0% {opacity: 0;}
  100% {opacity: 1;}
}

.navbar {
  background: rgba(0, 34, 68, 0.9);
  padding: 1rem 2rem;
  display: flex;
  justify-content: space-between;
  align-items: center;
  border-bottom: 1px solid #ffffff33;
  animation: slideDown 1.5s ease-in-out;
}

@keyframes slideDown {
  0% {transform: translateY(-100%); opacity: 0;}
  100% {transform: translateY(0); opacity: 1;}
}

.navbar h1 {
  color: white;
  margin: 0;
  font-weight: 600;
}

.hero {
  background: linear-gradient(to right, #4facfe, #00f2fe);
  padding: 3rem;
  border-radius: 10px;
  text-align: center;
  color: white;
  margin-bottom: 2rem;
  box-shadow: 0 0 30px rgba(0,0,0,0.4);
  animation: popIn 1.5s ease-out;
}

@keyframes popIn {
  0% {transform: scale(0.9); opacity: 0;}
  100% {transform: scale(1); opacity: 1;}
}

.section {
  padding: 2rem 0;
  animation: fadeIn 2s ease-in-out;
}

.review-card {
  background: white;
  color: black;
  padding: 10px;
  border-radius: 10px;
  margin-bottom: 10px;
  transition: transform 0.3s ease, box-shadow 0.3s ease;
}

.review-card:hover {
  transform: scale(1.05);
  box-shadow: 0 0 15px rgba(0,0,0,0.3);
}

.image-gallery {
  display: flex;
  gap: 1rem;
  flex-wrap: wrap;
  animation: fadeIn 2s ease-in-out;
}

.img-card {
  width: 200px;
  background: white;
  border-radius: 10px;
  overflow: hidden;
  text-align: center;
  box-shadow: 0 0 10px rgba(0,0,0,0.2);
  transition: transform 0.3s ease, box-shadow 0.3s ease;
}

.img-card img {
  width: 100%;
}

.img-card:hover {
  transform: scale(1.06);
  box-shadow: 0 0 20px rgba(255,255,255,0.4);
}

.footer {
  margin-top: 4rem;
  padding: 2rem 0;
  color: gray;
  text-shadow: none;
  background: rgba(0, 0, 0, 0.5);
  animation: fadeIn 2s ease-in-out;
}

button:hover {
  transform: scale(1.05);
  background-color: #00c9ff;
  transition: 0.3s ease;
}
</style>
""", unsafe_allow_html=True)

# PAGE HEADER
st.markdown("""
<div class="navbar">
    <h1>MediAssist Pro</h1>
</div>
<div class="hero">
    <h2>Your AI Health Companion</h2>
    <p>AI-powered healthcare platform designed to streamline your medical journey — from symptom analysis to intelligent billing.</p>
    <p>Experience the future of diagnostics, patient engagement, and medical insights all in one platform.</p>
</div>
""", unsafe_allow_html=True)

# Tabs layout
tab1, tab2, tab3, tab4 = st.tabs(["🏠 Home", "🧾 Billing", "🧪 Analyzer", "📞 Contact"])

with tab1:
    st.subheader("👤 Patient Details Form")
    col1, col2 = st.columns(2)
    with col1:
        st.text_input("Full Name")
        st.number_input("Age", min_value=0, max_value=120)
    with col2:
        st.selectbox("Gender", ["Male", "Female", "Other"])
        st.text_area("Previous Medical History")

    st.text_area("🤒 Symptoms (comma-separated)")
    if st.button("Submit", key="submit_form"):
        st.success("✅ Submitted Successfully!")

    st.markdown("""
    <div class="section">
        <h4>⭐ User Reviews</h4>
        <div class="review-card">"Saved my father from unnecessary tests! Loved it." – Sneha M.</div>
        <div class="review-card">"Our clinic integrated this AI — game changer." – Dr. A. Prasad</div>
        <div class="review-card">"Looks clean, easy, and professional! Best medical AI UI I've used." – Harsh S.</div>
    </div>
    <div class="section">
        <h4>🖼️ Healthcare in Action</h4>
        <div class="image-gallery">
            <div class="img-card">
                <img src="https://cdn.pixabay.com/photo/2016/03/31/20/11/stethoscope-1291216_960_720.png">
                <p>Stethoscope AI Tagging</p>
            </div>
            <div class="img-card">
                <img src="https://cdn.pixabay.com/photo/2020/01/21/18/38/laboratory-4784501_960_720.jpg">
                <p>Smart Lab Report Parsing</p>
            </div>
            <div class="img-card">
                <img src="https://cdn.pixabay.com/photo/2017/03/06/20/58/doctor-2127896_960_720.png">
                <p>Diagnosis with a Human Touch</p>
            </div>
            <div class="img-card">
                <img src="https://cdn.pixabay.com/photo/2019/04/04/11/58/doctor-4098452_960_720.jpg">
                <p>Modern Doctor Support</p>
            </div>
        </div>
    </div>
    """, unsafe_allow_html=True)

with tab2:
    st.subheader("🧾 Bill Generator")
    st.info("Bill generation feature coming soon! Stay tuned for smart billing powered by AI that simplifies your clinical workflow.")
    st.markdown("- Generate itemized digital bills in seconds.\n- Save billing history securely.\n- Link with patient records seamlessly.")

with tab3:
    st.subheader("🧪 Analyzer")
    st.warning("Analyzer module under development. Our AI will soon help analyze prescriptions, radiology reports and more!")
    st.markdown("- Upload scans for instant AI insights.\n- Decode complex reports with natural language.\n- AI-powered risk prediction & health tips.")

with tab4:
    st.subheader("📞 Contact Us")
    st.markdown("""
    - Email: support@mediassistpro.ai  
    - Phone: +91-9876543210  
    - Visit: MediAssist HQ, Khelgaon, Ranchi  

    For business inquiries, collaborations, or support, feel free to reach out. We’re building the future of AI healthcare!
    """)

# Footer
st.markdown("""
<div class="footer">
    <hr>
    <center>
        <img src="https://cdn.pixabay.com/photo/2016/03/31/20/11/stethoscope-1291216_960_720.png" width="80">
        <p>© 2025 MediAssist Pro | Designed by Navodit Sahai</p>
        <p>Empowering diagnosis. Enhancing care. One AI at a time.</p>
    </center>
</div>
""", unsafe_allow_html=True)
