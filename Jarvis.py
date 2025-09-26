import speech_recognition as sr
import webbrowser
import pyttsx3
import Musiclibrary

# initialize recognizer and text-to-speech engine
recognizer = sr.Recognizer()
engine = pyttsx3.init()

def speak(text):
    engine.say(text)
    engine.runAndWait()

def processcommand(c):
    print("Command received:", c)
    if "open youtube" in c.lower():
        speak("Opening YouTube")
        webbrowser.open("https://www.youtube.com")
    elif "open google" in c.lower():
        speak("Opening Google")
        webbrowser.open("https://www.google.com")
    elif "open facebook" in c.lower():
        speak("Opening Facebook")
        webbrowser.open("https://www.facebook.com")
    elif "open instagram" in c.lower():
        speak("Opening Instagram")
        webbrowser.open("https://www.instagram.com")
    elif "open linkedin" in c.lower():
        speak("Opening LinkedIn")
        webbrowser.open("https://www.linkedin.com")
    elif "play makhna" in c.lower():
        speak("Playing Makhna")
        webbrowser.open(Musiclibrary.music["makhna"])
    elif "play any song" in c.lower():
        speak("Playing Illahi")
        webbrowser.open(Musiclibrary.music["illahi"])
    elif "play all is well" in c.lower():
        speak("Playing All is Well")
        webbrowser.open(Musiclibrary.music["all is well"])
    elif "show news" in c.lower():
        speak("Here are some headlines from the Times of India")
        webbrowser.open("https://timesofindia.indiatimes.com/home/headlines")
    else:
        speak("Sorry, I didn't understand that command")

if __name__ == "__main__":
    speak("Initializing Jarvis")
    while True:
        try:
            with sr.Microphone() as source:
                print("Listening for wake word...")
                audio = recognizer.listen(source, timeout=5, phrase_time_limit=3)
                word = recognizer.recognize_google(audio)
                print("Heard:", word)

            if word.lower() == "jarvis":
                speak("Yes sir")
                print("Yes sir")

                # listen for the actual command
                with sr.Microphone() as source:
                    speak("Jarvis Activated. Listening for your command.")
                    print("Jarvis Activated. Listening for your command...")
                    audio = recognizer.listen(source, timeout=5, phrase_time_limit=5)
                    command = recognizer.recognize_google(audio)

                processcommand(command)

        except Exception as e:
            print("Error:", e)
