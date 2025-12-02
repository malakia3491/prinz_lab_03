import pandas as pd

from transformers import TextClassificationPipeline, pipeline

def make_pipeline(task: str, model_name: str):
    try:
        lang_detector = pipeline(task, model_name)
    except Exception as e:
        raise e
    
    return lang_detector

def detect_language(lang_detector: TextClassificationPipeline,  text: str, response_type=pd.DataFrame):
    try:
        result = lang_detector(text)[0]
    except Exception as e:
        raise e
    
    if(response_type==pd.DataFrame):
        return pd.DataFrame({'Метка языка': [result['label']], 'Уверенность': [round(result['score'], 2)]})
    
    return result

def ini():
    task = "text-classification"
    model_name = "papluca/xlm-roberta-base-language-detection"
    lang_detector = make_pipeline(task, model_name)
    return lang_detector