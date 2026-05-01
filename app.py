# ChatBot
import pyttsx3
import speech_recognition as sr
import webbrowser as wb
import time

recogniser = sr.Recognizer()
engine = pyttsx3.init()
# Speak Function
def speak(text):
    print("Chatbot",text)
    engine.say(text)
    engine.runAndWait()
# Listen Function
def listen():
    with sr.Microphone() as source:
        print("Listening")
        recogniser.adjust_for_ambient_noise(source)
        audio = recogniser.listen(source)
    try:
        command = recogniser.recognize_google(audio).lower()
        print("You",command)
        return command
    except:
        return ""
    # Chatbot Functions
def chatbot():
    speak("Hello! Say Linkedin,Github,Youtube, Say Bye to exit")
    while True:
        user_input = listen()
        if "youtube" in user_input:
            speak("Opening Youtube")
            time.sleep(1)
            wb.open("https://www.youtube.com/")
        elif "google" in user_input:
            speak("Opening Google")
            time.sleep(1)
            wb.open("https://www.google.com/")
        elif "linkedin" in user_input:
            speak("Opening Linkedin")
            time.sleep(1)
            wb.open("https://www.linkedin.com/feed/")
        elif "github" in user_input:
            speak("Opening Github")
            time.sleep(1)
            wb.open("https://www.github.com/")
        elif "bye" in user_input:
            speak("GoodBye!")
            break
        else:
            speak("I cannot understand that")

chatbot()