import streamlit as st
import joblib
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.by import By
from webdriver_manager.chrome import ChromeDriverManager
import re
import time


model = joblib.load("logreg_model.pkl")
vectorizer = joblib.load("tfidf_vectorizer.pkl")


def preprocess(text):
    text = text.lower()
    text = re.sub(r'[^a-z0-9\s]', ' ', text)
    text = re.sub(r'\s+', ' ', text).strip()
    return text


def fetch_reviews(url, max_reviews=100):
    options = Options()
    options.add_argument("--headless")
    service = Service(ChromeDriverManager().install())
    driver = webdriver.Chrome(service=service, options=options)
    driver.get(url)
    time.sleep(3)
    reviews = []
    blocks = driver.find_elements(By.CSS_SELECTOR, "span[data-hook='review-body']")
    for b in blocks:
        text = b.text.strip()
        if text:
            reviews.append(text)
        if len(reviews) >= max_reviews:
            break
    driver.quit()
    return reviews


def predict_reviews(reviews):
    reviews_clean = [preprocess(r) for r in reviews]
    X_vec = vectorizer.transform(reviews_clean)
    preds = model.predict(X_vec)
    return ["Genuine" if p == 1 else "Fake" for p in preds]

st.title("🛒 Amazon Fake Review Detector (Classic ML)")

url = st.text_input("Enter Amazon Product URL:")
num_reviews = st.slider("Number of reviews to fetch:", 5, 50, 10)

if st.button("Check Reviews") and url:
    st.warning("Fetching reviews...")
    try:
        reviews = fetch_reviews(url, max_reviews=num_reviews)
        if not reviews:
            st.error("No reviews found!")
        else:
            predictions = predict_reviews(reviews)
            for i, (rev, label) in enumerate(zip(reviews, predictions), 1):
                color = "green" if label == "Genuine" else "red"
                st.markdown(f"**{i}. Review:** {rev}")
                st.markdown(f"<span style='color:{color}; font-weight:bold'>Prediction: {label}</span><br>", unsafe_allow_html=True)
    except Exception as e:
        st.error(f"Error fetching reviews: {e}")
