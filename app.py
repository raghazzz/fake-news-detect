import streamlit as st
import pickle

# Load model
model = pickle.load(open("fake_news_pipeline.pkl", "rb"))

st.title("📰 Fake News Detector")
st.write("Enter news content below to classify it as **Real** or **Fake**.")

user_input = st.text_area("Paste news text here:", height=200)

if st.button("Predict"):
    if user_input.strip() == "":
        st.warning("Please enter some text.")
    else:
        prediction = model.predict([user_input])[0]
        
        if prediction == 1 or prediction == "REAL":
            st.success("🟢 This news appears to be **REAL**.")
        else:
            st.error("🔴 This news appears to be **FAKE**.")
