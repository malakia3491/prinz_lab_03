import streamlit as st
from transformers import pipeline

st.image("image.png")


st.title('Классификация текста по языку')
st.subheader('Авторы: Алёшкин и Вологин')


lang_detector = pipeline("text-classification","papluca/xlm-roberta-base-language-detection")
text = "Я сделал лабораторную"
lang_detector(text)