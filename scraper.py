from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.by import By
from webdriver_manager.chrome import ChromeDriverManager
import time
import re


def to_review_page(url):
    asin_match = re.search(r'/dp/([A-Z0-9]{10})', url)
    if asin_match:
        asin = asin_match.group(1)
        return f"https://www.amazon.in/product-reviews/{asin}/"
    return url

def fetch_amazon_reviews(url, max_reviews=20):
    
    url = to_review_page(url)

    options = Options()
   
    options.add_argument("--disable-gpu")
    options.add_argument("--no-sandbox")

    service = Service(ChromeDriverManager().install())
    driver = webdriver.Chrome(service=service, options=options)
    
    driver.get(url)
    time.sleep(3)

    reviews = []

    while len(reviews) < max_reviews:
       
        driver.execute_script("window.scrollTo(0, document.body.scrollHeight);")
        time.sleep(2)

       
        blocks = driver.find_elements(By.CSS_SELECTOR, "span[data-hook='review-body']")
        
        for b in blocks:
            text = b.text.strip()
            if text and text not in reviews:
                reviews.append(text)
                if len(reviews) >= max_reviews:
                    break

       
        try:
            next_btn = driver.find_element(By.CSS_SELECTOR, "li.a-last a")
            next_btn.click()
            time.sleep(3)
        except:
            print("No more pages.")
            break

    driver.quit()
    return reviews
