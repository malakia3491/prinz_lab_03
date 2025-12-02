import asyncio
from PIL import Image

from app import ui
from api.ini import initialize

def main():
    image = Image.open("./static/image.png")
    ui(image=image)    
        
async def async_main():
    uvicorn_server = initialize()
    await uvicorn_server.serve()

if __name__ == '__main__':
    asyncio.run(async_main())        