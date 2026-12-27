"""
FREELLMAPI IMAGE GENERATION
توليد الصور السحابي عبر FreeLLMAPI Auto model
يستخدم التوكن: freellmapi-777435a0bb55cf14abe66da68856951c5f065fd5f401dea1
"""
import json
import os
import base64

API_BASE = "http://127.0.0.1:31415"
API_KEY = "freellmapi-777435a0bb55cf14abe66da68856951c5f065fd5f401dea1"


def generate_image(prompt, size="1024x1024", model="auto", retries=2):
    """Generate an image from text prompt using FreeLLMAPI.
    Tries model 'auto' first, then falls back to other models on failure."""
    import requests
    import base64
    import urllib.request

    # Ordered list of models to try
    models_to_try = ["auto", "gemini-3.8-flash", "glm-5.3-flash"]

    last_error = None
    for attempt_model in models_to_try:
        try_count = 0
        while True:
            url = f"{API_BASE}/v1/images/generations"
            headers = {
                "Authorization": f"Bearer {API_KEY}",
                "Content-Type": "application/json",
            }
            payload = {
                "model": attempt_model,
                "prompt": prompt,
                "size": size,
            }
            try:
                resp = requests.post(url, headers=headers, json=payload, timeout=120)
                if resp.status_code == 200:
                    data = resp.json()
                    if "data" in data and len(data["data"]) > 0:
                        img_data = data["data"][0]
                        if "b64_json" in img_data:
                            image_bytes = base64.b64decode(img_data["b64_json"])
                            return image_bytes
                        elif "url" in img_data:
                            return urllib.request.urlopen(img_data["url"]).read()
                    return None
                else:
                    last_error = f"Error {resp.status_code}: {resp.text[:200]}"
            except Exception as e:
                last_error = str(e)

            # If not the last model or we have retries left, continue
            if attempt_model == models_to_try[-1]:
                # Last model - return error after one attempt
                return None
            # Otherwise try next model
            break

    return None


def generate_anime_scene(prompt, size=(2400, 1800)):
    """Generate an anime-style scene illustration optimized for book cover."""
    full_prompt = f"""{prompt}
Style: Japanese anime manga, professional children's picture book illustration,
highly detailed, vibrant colors, clean lines, full bleed, 216x216mm at 300 DPI,
no text, transparent background where possible"""
    img_bytes = generate_image(full_prompt, size=f"{size[0]}x{size[1]}")
    if img_bytes:
        return img_bytes
    return None


def main():
    print("FreeLLMAPI Image Generation Client")
    print("Testing with prompt: 'cute anime girl pink hair magic wand'")
    img = generate_anime_scene("cute anime girl pink hair magic wand, manga style")
    if img:
        print(f"Generated image: {len(img)} bytes")
        # Save test
        with open("/tmp/test_freellmapi.png", "wb") as f:
            f.write(img)
        print("Saved to /tmp/test_freellmapi.png")
    else:
        print("Failed to generate image")


if __name__ == "__main__":
    main()
