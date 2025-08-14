import os

def list_images(directory: str):
    supported_ext = {".jpg", ".jpeg", ".png", ".webp"}
    return [
        os.path.join(directory, f)
        for f in os.listdir(directory)
        if os.path.splitext(f)[1].lower() in supported_ext
    ]