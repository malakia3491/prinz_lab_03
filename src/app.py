import streamlit as st
from PIL.ImageFile import ImageFile

from ini import ini
from model import detect_language

def ui(image: ImageFile):
    st.image(image)
    st.title('Классификация языка по тексту')  
    st.write("Авторы: Алёшкин Александр и Вологин Никита")    

    @st.cache_resource
    def load_model():
        return ini()

    with st.spinner('Инициализация пайплайна...'): 
        lang_detector = load_model()
        st.success('Инициализация завершена!') 

    input_text = st.text_area("Введите текст на целевом языке:", "") 

    if st.button('Определить язык'):
        if input_text and lang_detector:
            with st.spinner('Анализируем данные...'):
                result = detect_language(lang_detector=lang_detector, text=input_text)
                st.success('Анализ завершен!')

            st.subheader("Обнаруженный язык")
            st.dataframe(result)
        else:
            st.warning("Пожалуйста, введите текст для анализа.")