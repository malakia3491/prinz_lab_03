from PIL import Image

from app import ui

def main():
    image = Image.open("./static/image.png")
    ui(image=image)    
        
if __name__ == '__main__':
    main()