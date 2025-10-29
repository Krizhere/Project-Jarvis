import speech_recognition as sr
import webbrowser
import pyttsx3
import musicLibrary
import requests
import time

recognizer = sr.Recognizer()
engine = pyttsx3.init()
newsApi = "e64d3014b83045b297f70d7a031c549b"

def speak(text):
    engine.stop()  # Ensure any ongoing speech is stopped
    engine.say(text)
    engine.runAndWait()
    time.sleep(0.3)  # Short delay to prevent mic conflict

def processCommand(c):
    if "open youtube" in c.lower():
        speak("Opening YouTube.")
        webbrowser.open("https://youtube.com")
    elif "open google" in c.lower():
        speak("Opening Google.")
        webbrowser.open("https://google.com")
    elif "open facebook" in c.lower():
        speak("Opening Facebook.")
        webbrowser.open("https://facebook.com")
    elif "open linkedin" in c.lower():
        speak("Opening LinkedIn.")
        webbrowser.open("https://linkedin.com")

    elif c.lower().startswith("play"):
        song = c.lower().split(" ")[1]
        if song in musicLibrary.music:
            speak(f"Playing {song}.")
            link = musicLibrary.music[song]
            webbrowser.open(link)
        else:
            speak("Sorry, I couldn't find that song.")

    elif "news" in c.lower():
        speak("Fetching latest news headlines.")
        r = requests.get(f"https://newsapi.org/v2/top-headlines?country=us&apiKey={newsApi}")
        if r.status_code == 200:
            data = r.json()
            articles = data.get('articles', [])
            for article in articles[:5]:  # Limit to 5 headlines
                print(article['title'])
        else:
            speak("Sorry, I couldn’t fetch the news right now.")

if __name__ == "__main__":
    speak("Jarvis is ready to help you.")
    while True:
        print("recognizing...")
        r = sr.Recognizer()

        try:
            with sr.Microphone() as source:
                print("Listening...")
                audio = r.listen(source, timeout=2, phrase_time_limit=1)
            word = r.recognize_google(audio)

            if word.lower() == "jarvis":
                print("Yes?")
                with sr.Microphone() as source:
                    print("Jarvis Active...")
                    audio = r.listen(source)
                    command = r.recognize_google(audio)
                    print("Command:", command)
                    processCommand(command)

        except sr.WaitTimeoutError:
            pass
        except Exception as e:
            print("Error:", e)
