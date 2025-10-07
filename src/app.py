import streamlit as st
from PIL.ImageFile import ImageFile

from ini import ini
from model import detect_language

def ui(image: ImageFile):
    st.image(image)
    st.title('Классификация языка по тексту')  
    st.write("Авторы: Алёшкин Александр и Вологин Никита")    

    with st.spinner('Инициализация пайплайна...'): 
        lang_detector = ini()
        st.success('Инициализация завершена!') 

    input_text = st.text_area("Введите текст на целевом языке:", "") 

    if input_text and lang_detector: 
        with st.spinner('Анализируем данные...'): 
            result = detect_language(lang_detector=lang_detector, text=input_text)
            st.success('Анализ завершен!') 

        st.subheader("Обнаруженный язык") 
        st.dataframe(result)