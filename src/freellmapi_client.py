"""
FREELLMAPI CLIENT
الاتصال بخدمة FreeLLMAPI المحلية للتوليد السحابي (صور، نصوص، فيديو)
باستخدام التوكن: freellmapi-777435a0bb55cf14abe66da68856951c5f065fd5f401dea1
"""
import json
import os
import base64

API_BASE = "http://127.0.0.1:31415"
API_KEY = "freellmapi-777435a0bb55cf14abe66da68856951c5f065fd5f401dea1"


def chat_completion(messages, model="claude-sonnet-4-5", max_tokens=500, temperature=0.7):
    """إرسال طلب Chat Completion وتحقيق الرد."""
    url = f"{API_BASE}/v1/chat/completions"
    headers = {
        "Authorization": f"Bearer {API_KEY}",
        "Content-Type": "application/json",
    }
    payload = {
        "model": model,
        "messages": messages,
        "max_tokens": max_tokens,
        "temperature": temperature,
    }
    import requests
    resp = requests.post(url, headers=headers, json=payload, timeout=60)
    if resp.status_code == 200:
        return resp.json()["choices"][0]["message"]["content"]
    else:
        return f"Error: {resp.status_code} - {resp.text[:200]}"


def generate_image(prompt, model="fusion", size="1024x1024"):
    """طلب توليد صورة من الموديل."""
    url = f"{API_BASE}/v1/images/generations"
    headers = {
        "Authorization": f"Bearer {API_KEY}",
        "Content-Type": "application/json",
    }
    payload = {
        "model": model,
        "prompt": prompt,
        "size": size,
    }
    import requests
    resp = requests.post(url, headers=headers, json=payload, timeout=120)
    if resp.status_code == 200:
        data = resp.json()
        if "image" in data and "b64_json" in data["image"]:
            return base64.b64decode(data["image"]["b64_json"])
        return data
    return f"Image error: {resp.status_code} - {resp.text[:200]}"


def generate_text(prompt, model="gemini-3.8-flash", max_tokens=500):
    """طلب توليد نص إبداعي (للحكاية أو التغليف)."""
    messages = [
        {"role": "system", "content": "You are a children's book writer. Write engaging, age-appropriate Arabic text for a picture book scene."},
        {"role": "user", "content": prompt},
    ]
    content = chat_completion(messages, model=model, max_tokens=max_tokens)
    return content


def transcribe_audio(audio_path):
    """Convert audio to text using Whisper-like endpoint if available."""
    url = f"{API_BASE}/v1/audio/transcriptions"
    headers = {
        "Authorization": f"Bearer {API_KEY}",
        "Content-Type": "application/json",
    }
    # Try different endpoint patterns
    payload = {"model": "whisper", "file": audio_path}
    import requests
    try:
        resp = requests.post(url, headers=headers, json=payload, timeout=60)
        if resp.status_code == 200:
            return resp.json().get("text", "")
    except Exception as e:
        pass
    # Also try / transcriptions/post
    return ""


# Helper: Encode image to base64 for sending
def encode_image_to_base64(image_path):
    with open(image_path, "rb") as f:
        return base64.b64encode(f.read()).decode("utf-8")


def main():
    print("FreeLLMAPI Client initialized")
    print(f"Models available: auto, fusion, claude-opus-4-5, claude-sonnet-4-5, glm-5.3-flash, gemini-3.8-flash")
    print(f"API Base: {API_BASE}")


if __name__ == "__main__":
    main()
