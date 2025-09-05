"""
Ubuntu-Inspired Image Fetcher
"I am because we are"
"""

import os
import requests
from urllib.parse import urlparse

def fetch_image():
    # Ask user for the image URL
    url = input("Enter the URL of an image: ").strip()

    # Create the directory if it doesn’t exist
    save_dir = "Fetched_Images"
    os.makedirs(save_dir, exist_ok=True)

    try:
        # Try fetching the image
        response = requests.get(url, stream=True, timeout=10)
        response.raise_for_status()  # Raise error for bad status codes

        # Extract filename from the URL
        parsed_url = urlparse(url)
        filename = os.path.basename(parsed_url.path)

        if not filename:  # If no filename, generate one
            filename = "downloaded_image.jpg"

        filepath = os.path.join(save_dir, filename)

        # Save the image in binary mode
        with open(filepath, "wb") as f:
            for chunk in response.iter_content(1024):
                f.write(chunk)

        print(f"✅ Image successfully saved as {filepath}")

    except requests.exceptions.HTTPError as http_err:
        print(f"❌ HTTP error occurred: {http_err}")
    except requests.exceptions.ConnectionError:
        print("❌ Connection error. Please check your internet connection.")
    except requests.exceptions.Timeout:
        print("❌ Request timed out. Try again later.")
    except Exception as err:
        print(f"❌ An error occurred: {err}")

if __name__ == "__main__":
    fetch_image()

