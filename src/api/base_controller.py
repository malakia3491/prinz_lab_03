from fastapi import APIRouter

router = APIRouter()

@router.get('/', response_model=dict)
def root() -> dict:
    return {'result': 'Go to .../docs'}