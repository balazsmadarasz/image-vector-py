from embed import embed_text
from db import search_images

print("🔍 AI Image Search")
print("Type a search query (e.g., 'dog in the park'). Type 'exit' or press Enter to quit.")

while True:
    query = input("\nSearch: ").strip()
    if query.lower() == "exit" or query == "":
        print("👋 Exiting.")
        break

    query_emb = embed_text(query)
    results = search_images(query_emb, limit=5)

    if not results:
        print("⚠ No results found.")
        continue

    print(f"\n📌 Results for: \"{query}\"")
    for path, caption, distance in results:
        print(f"📷 {path} — \"{caption}\" (distance: {distance:.4f})")