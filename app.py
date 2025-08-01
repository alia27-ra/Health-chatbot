import streamlit as st
from backend import get_health_response

st.set_page_config(page_title="🩺 General Health Chatbot")

st.title("🩺 General Health Query Chatbot")
st.write("Ask any general health-related question. The assistant will respond in simple language.")

user_input = st.text_input("🔍 Enter your health question:")

if st.button("Send"):
    if user_input.strip() != "":
        try:
            answer = get_health_response(user_input)
            st.success("💬 Answer:")
            st.write(answer)
        except Exception as e:
            st.error(f"❌ Error: {str(e)}")
    else:
        st.warning("Please enter a question.")

