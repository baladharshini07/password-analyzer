# app.py
import streamlit as st
from analyzer import get_strength_score
from breach_checker import check_breach
from wordlist import is_common_password

st.set_page_config(page_title="Password Analyzer", page_icon="🔐")
st.title("🔐 Password Strength Analyzer")
st.caption("Your password is never stored or sent anywhere.")

password = st.text_input("Enter a password to analyze:", type="password", placeholder="Type here...")

if password:
    result = get_strength_score(password)
    st.subheader(result["label"])
    st.progress(result["score"] / 100)
    col1, col2, col3 = st.columns(3)
    col1.metric("Score",   f"{result['score']}/100")
    col2.metric("Entropy", f"{result['entropy']} bits")
    col3.metric("Length",  result["length"])
    if is_common_password(password):
        st.error("⚠️ This is a commonly used password!")
    if result["feedback"]:
        st.subheader("💡 Suggestions")
        for tip in result["feedback"]:
            st.warning(tip)
    st.subheader("🔍 Breach Check")
    if st.button("Check if password was leaked"):
        with st.spinner("Checking..."):
            breach = check_breach(password)
        if "error" in breach:
            st.warning(f"Could not check: {breach['error']}")
        elif breach["breached"]:
            st.error(f"❌ Found in {breach['count']:,} data breaches!")
        else:
            st.success("✅ Not found in any known breaches.")