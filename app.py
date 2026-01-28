import streamlit as st
import requests
from bs4 import BeautifulSoup

st.title("다나와 최저가 조회")

models = [
    "픽셀리스 X2400 HDMI",
    "픽셀리스 X2700 HDMI",
    "픽셀리스 PLS-E40R5K60B",
    "픽셀리스 PLS-E49R5K60B"
]

for model in models:
    url = f"https://search.danawa.com/dsearch.php?query={model}"
    headers = {"User-Agent": "Mozilla/5.0"}
    res = requests.get(url, headers=headers)
    soup = BeautifulSoup(res.text, "html.parser")

    price = soup.select_one(".price_real strong")

    if price:
        st.write(f"✅ {model} : {price.text}원")
    else:
        st.write(f"❌ {model} : 가격 없음")

