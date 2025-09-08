import os
import uuid
import requests
from urllib.parse import urlparse

MAX_SIZE = 10 * 1024 * 1024  # 10 MB

def fetch_image(url):
    if not url:
        print("No URL provided.")
        return
    parsed = urlparse(url)
    if not parsed.scheme:
        url = "http://" + url
        parsed = urlparse(url)

    os.makedirs("Fetched_Images", exist_ok=True)

    try:
        r = requests.get(url, stream=True, timeout=10)
        r.raise_for_status()

        content_type = r.headers.get("Content-Type", "")
        if not content_type.startswith("image/"):
            print(f"✗ URL does not point to an image (Content-Type: {content_type})")
            return

        content_length = r.headers.get("Content-Length")
        if content_length and int(content_length) > MAX_SIZE:
            print("✗ File too large (>10 MB). Skipping.")
            return

        filename = os.path.basename(parsed.path)
        if not filename:
            ext = content_type.split("/")[-1] if "/" in content_type else "jpg"
            filename = f"downloaded_{uuid.uuid4().hex[:8]}.{ext}"

        filepath = os.path.join("Fetched_Images", filename)
        base, ext = os.path.splitext(filename)
        counter = 1
        while os.path.exists(filepath):
            filepath = os.path.join("Fetched_Images", f"{base}_{counter}{ext}")
            counter += 1

        with open(filepath, "wb") as f:
            for chunk in r.iter_content(chunk_size=8192):
                if chunk:
                    f.write(chunk)

        print(f"✓ Successfully fetched: {os.path.basename(filepath)}")
        print(f"✓ Image saved to {filepath}")
        print("\nConnection strengthened. Community enriched.")

    except requests.exceptions.RequestException as e:
        print(f"✗ Connection error: {e}")
    except Exception as e:
        print(f"✗ An error occurred: {e}")
    finally:
        try:
            r.close()
        except:
            pass

def main():
    print("Welcome to the Ubuntu Image Fetcher")
    print("A tool for mindfully collecting images from the web\n")
    url = input("Please enter the image URL: ").strip()
    fetch_image(url)

if __name__ == "__main__":
    main()
