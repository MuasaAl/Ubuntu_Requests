import requests
import os
import hashlib
from urllib.parse import urlparse
from datetime import datetime

FETCH_DIR = "Fetched_Images"

def sanitize_filename(url):
    parsed = urlparse(url)
    filename = os.path.basename(parsed.path)
    if not filename or '.' not in filename:
        filename = f"image_{datetime.now().strftime('%Y%m%d_%H%M%S')}.jpg"
    return filename

def is_duplicate(image_data):
    image_hash = hashlib.md5(image_data).hexdigest()
    for existing_file in os.listdir(FETCH_DIR):
        existing_path = os.path.join(FETCH_DIR, existing_file)
        try:
            with open(existing_path, 'rb') as f:
                if hashlib.md5(f.read()).hexdigest() == image_hash:
                    return True
        except Exception:
            continue
    return False

def fetch_and_save(url):
    try:
        response = requests.get(url, timeout=10)
        response.raise_for_status()

        # Check content type
        content_type = response.headers.get("Content-Type", "")
        if not content_type.startswith("image/"):
            print(f"✗ Skipped (Not an image): {url}")
            return

        image_data = response.content
        if is_duplicate(image_data):
            print(f"✗ Skipped (Duplicate image): {url}")
            return

        filename = sanitize_filename(url)
        filepath = os.path.join(FETCH_DIR, filename)

        with open(filepath, 'wb') as f:
            f.write(image_data)

        print(f"✓ Successfully fetched: {filename}")
        print(f"✓ Image saved to {filepath}")

    except requests.exceptions.RequestException as e:
        print(f"✗ Connection error: {e}")
    except Exception as e:
        print(f"✗ An error occurred: {e}")

def main():
    print("🌍 Welcome to the Ubuntu Image Fetcher")
    print("A tool for mindfully collecting images from the web\n")

    os.makedirs(FETCH_DIR, exist_ok=True)

    urls = input("🔗 Enter image URLs separated by commas:\n").split(',')

    for url in map(str.strip, urls):
        if url:
            fetch_and_save(url)

    print("\nConnection strengthened. Community enriched.")

if __name__ == "__main__":
    main()