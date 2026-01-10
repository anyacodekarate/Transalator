import speech_recognition as sr
import requests
from gtts import gTTS
from playsound import playsound
import os
import uuid

def speak(text, lang="hi"):
    print("🗣 Speaking...")
    filename = f"voice_{uuid.uuid4()}.mp3"

    tts = gTTS(text=text, lang=lang)
    tts.save(filename)

    playsound(filename)
    os.remove(filename)

def speech_to_text():
    recognizer = sr.Recognizer()

    with sr.Microphone() as source:
        print("🎤 Please speak now in English...")
        recognizer.adjust_for_ambient_noise(source)
        audio = recognizer.listen(source)

    try:
        print("🎧 Recognizing speech...")
        text = recognizer.recognize_google(audio, language="en-US")
        print(f"✔️ You said: {text}")
        return text

    except sr.UnknownValueError:
        print("❌ Could not understand audio.")
    except sr.RequestError as e:
        print(f"❌ API error: {e}")

    return ""

def translate_text(text, target_language="hi"):
    try:
        url = "https://translate.googleapis.com/translate_a/single"
        params = {
            "client": "gtx",
            "sl": "en",
            "tl": target_language,
            "dt": "t",
            "q": text
        }
        response = requests.get(url, params=params, timeout=10)
        result = response.json()
        translated = result[0][0][0]
        print(f"🌎 Translated Text: {translated}")
        return translated
    except Exception as e:
        print("⚠️ Translation failed:", e)
        return text

# ---------- LANGUAGE MENU ----------
def display_language_options():
    print("\n🌐 Choose Translation Language:")
    print("1. Hindi (hi)")
    print("2. Tamil (ta)")
    print("3. Telugu (te)")
    print("4. Bengali (bn)")
    print("5. Marathi (mr)")
    print("6. Gujarati (gu)")
    print("7. Malayalam (ml)")
    print("8. Punjabi (pa)")

    choice = input("👉 Enter choice (1-8): ")

    languages = {
        "1": "hi",
        "2": "ta",
        "3": "te",
        "4": "bn",
        "5": "mr",
        "6": "gu",
        "7": "ml",
        "8": "pa"
    }

    return languages.get(choice, "hi")


# ---------- MAIN ----------
def main():
    target_language = display_language_options()

    original_text = speech_to_text()

    if original_text:
        translated_text = translate_text(original_text, target_language)
        speak(translated_text, target_language)
        print("🔊 Translation spoken successfully!")


if __name__ == "__main__":
    main()
