import streamlit as st
from pathlib import Path

st.title("Media")

st.header("Image")

# 서버의 이미지 
# - 실행 위치와 상관없이 앱 파일 옆의 cat.jpg 찾기
st.image(Path(__file__).parent / "cat.jpg", caption="냥냥냥냥냥")

# 웹 이미지
if st.checkbox("외부 URL 이미지 표시"):
    st.image("https://i.pinimg.com/originals/1c/66/6b/1c666bd9ed9c2fc5fe2fd9893159e2d6.jpg")