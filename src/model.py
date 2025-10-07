import pandas as pd

from transformers import TextClassificationPipeline, pipeline

def make_pipeline(task: str, model_name: str):
    try:
        lang_detector = pipeline(task, model_name)
    except Exception as e:
        raise e
    
    return lang_detector

def detect_language(lang_detector: TextClassificationPipeline,  text: str) -> dict:
    try:
        result = lang_detector(text)[0]
    except Exception as e:
        raise e
    print(result)
    return pd.DataFrame({'Метка языка': [result['label']], 'Уверенность': [round(result['score'], 2)]})