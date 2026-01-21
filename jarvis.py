import speech_recognition as sr
import wikipedia
import webbrowser
import datetime
import sys
import pyttsx3
import time

# ================= SPEAK FUNCTION (FIXED) =================
def speak(text):
    print("Jarvis:", text)
    engine = pyttsx3.init('sapi5')   # RE-INITIALIZE every time
    engine.setProperty('rate', 170)
    engine.setProperty('volume', 1.0)
    voices = engine.getProperty('voices')
    engine.setProperty('voice', voices[0].id)
    engine.say(text)
    engine.runAndWait()
    engine.stop()
    time.sleep(0.3)   # small delay to release audio

# ================= TAKE COMMAND =================
def takeCommand():
    recognizer = sr.Recognizer()
    with sr.Microphone() as source:
        print("Listening...")
        recognizer.adjust_for_ambient_noise(source, duration=0.5)
        audio = recognizer.listen(source)

    try:
        print("Recognizing...")
        query = recognizer.recognize_google(audio, language='en-in')
        print("You said:", query)
        return query.lower()
    except Exception:
        speak("Sorry, I did not understand. Please repeat.")
        return ""

# ================= WISH =================
def wishMe():
    hour = datetime.datetime.now().hour
    if hour < 12:
        speak("Good Morning Pradyumna")
    elif hour < 18:
        speak("Good Afternoon Pradyumna")
    else:
        speak("Good Evening Pradyumna")

    speak("I am Pradyumna's AI Assistant. How can I help you?")

# ================= MAIN LOGIC =================
def runJarvis():
    wishMe()
    while True:
        query = takeCommand()

        if query == "":
            continue

        elif "time" in query:
            time_now = datetime.datetime.now().strftime("%H:%M:%S")
            speak(f"The time is {time_now}")

        elif "who made you" in query:
            speak("I was created by Pradyumna as an AI project")

        elif "who are you" in query or "how are you" in query:
            speak("I am Jarvis, an AI voice assistant created by Pradyumna")

        elif "open google" in query:
            speak("Opening Google")
            webbrowser.open("https://www.google.com")

        elif "open youtube" in query:
            speak("Opening YouTube")
            webbrowser.open("https://www.youtube.com")

        elif "wikipedia" in query:
            speak("Searching Wikipedia")
            topic = query.replace("wikipedia", "").strip()
            try:
                result = wikipedia.summary(topic, sentences=2)
                speak(result)
            except:
                speak("Sorry, I could not find that")

        elif "exit" in query or "sleep" in query or "quit" in query:
            speak("Goodbye Pradyumna. Have a nice day")
            sys.exit()

        else:
            speak("Sorry, I don't know how to do that yet")

# ================= START =================
if __name__ == "__main__":
    runJarvis()




