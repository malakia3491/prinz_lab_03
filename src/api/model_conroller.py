from fastapi import APIRouter
from pydantic import BaseModel

from model import detect_language, ini

router = APIRouter()
router.prefix = '/model'
router.tag = 'language_predictor'

lang_detector = ini()

class LanguageRequestSchema(BaseModel):
    text: str

@router.post('/predict_language', response_model=dict)
def predict_language(request: LanguageRequestSchema) -> dict:
    result = detect_language(lang_detector=lang_detector, text=request.text, response_type=dict)
    return result