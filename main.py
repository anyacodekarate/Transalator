import speech_recognition as sr
import requests
from gtts import gTTS
from playsound import playsound
import os
import uuid

def speak(text,lang="hi"):
    print("Speaking.....")
    filename=f"voice_{uuid.uuid4()}.mp3"

    tts=gTTS( text=text, lang=lang)
    tts.save(filename)

    playsound(filename)
    os.remove(filename)

def speech_to_text():
    recognizer=sr.Recognizer()

    with sr.Microphone() as source:
        print("Please speak in englishhhh...")
        recognizer.adjust_for_ambient_noise(source)
        audio=recognizer.listen(source)

    try:
        print("Recognizing speech....")
        text=recognizer.recognize_google(audio,language="en-US")
        print(f"You said: {text}")
        return text
    except sr.UnknownValueError:
        print("Could not understand audio")
    except sr.RequestError as e:
        print(f"API error: {0}")
    return ""

def translate_text(text,target_language="hi"):
    url="https://libertranslate.de/translate"

    payload={
        "q":text,
        "source":"en",
        "target":target_language,
        "format":"text"
     }
    
    try:

        response=requests.post(url,data=payload,timeout=10)
        result=response.json()
        translated=result["translatedText"]
        print(f"Translated Text: {translated}")
        return translated
    except Exception as e:
        print("Translation failed . Using original text")
        return text
    
def display_language_options():
    print("\n Available Transalation Languages")
    print("1. Hindi (hi)")
    print("2. Tamil (ta)")
    print("3. Telegu (te)")
    print("4. Bengali (bn)")
    print("5. Malayalam (ml)")

    choice=input("Enter choice (1-5):")

    languages={
        "1":"hi",
        "2":"ta",
        "3":"te",
        "4":"bn",
        "5":"ml"
    }
    return languages.get(choice,"hi")

def main():
    target_language=display_language_options()
    original_text=speech_to_text()

    if original_text:
        translated_text=translate_text(original_text,target_language)
        speak(translated_text,target_language)
        print("Translation spoken successfully")

if __name__=="__main__":
    main()
    