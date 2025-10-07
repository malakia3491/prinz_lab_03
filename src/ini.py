from model import make_pipeline

def ini():
    task = "text-classification"
    model_name = "papluca/xlm-roberta-base-language-detection"
    lang_detector = make_pipeline(task, model_name)
    return lang_detector