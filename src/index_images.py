from tqdm import tqdm
from embed import embed_image, generate_caption
from db import create_table, insert_image
from utils import list_images

IMAGE_DIR = "images"

create_table()
image_paths = list_images(IMAGE_DIR)

for path in tqdm(image_paths):
    caption = generate_caption(path)
    emb = embed_image(path)
    insert_image(path, caption, emb)
    print(f"✅ {path} → \"{caption}\"")