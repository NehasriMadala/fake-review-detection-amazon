# fake-review-detection-amazon
Detect fake Amazon reviews using ML and NLP. Includes Selenium scraper, Logistic Regression model, TF-IDF vectorization, and a Streamlit app for live review prediction.
# 🛒 Amazon Fake Review Detection

## Overview
This project detects fake reviews on Amazon products using Machine Learning (Logistic Regression) and Natural Language Processing (NLP). It includes web scraping, model training, and a user-friendly Streamlit app for live predictions.

---

## Features
- **Web Scraper (`scraper.py`)**: Uses Selenium to fetch Amazon product reviews automatically.  
- **Model Training (`train_model.py`)**: Preprocesses review text, vectorizes with TF-IDF, and trains a Logistic Regression classifier.  
- **Streamlit App (`app.py`)**: Input an Amazon product URL, fetch reviews, and predict whether they are **Genuine** or **Fake**.  
- Visual display of predictions with colored labels for clarity.  

---

## Technologies Used
- Python  
- Pandas, NumPy  
- Scikit-learn  
- Selenium, Webdriver-manager  
- Streamlit  

---

## Installation
1. Clone the repository:
```bash
git clone https://github.com/yourusername/fake-review-detection-amazon.git
cd fake-review-detection-amazon
