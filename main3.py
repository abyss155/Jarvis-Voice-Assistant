import speech_recognition as sr
import webbrowser
import pyttsx3
import musiclibrary
import requests
import google.generativeai as genai

recognizer = sr.Recognizer()
engine = pyttsx3.init()
news_api_key = "1e7facd313a74f44aec3a73fea3fcc79"

def speak(text):
    engine.say(text)
    engine.runAndWait()

def processCommand(command):
    command = command.lower()

    if "open google" in command:
        webbrowser.open("https://google.com")
    elif "open youtube" in command:
        webbrowser.open("https://youtube.com")
    elif "open facebook" in command:
        webbrowser.open("https://facebook.com")
    elif command.startswith("play"):
        song = command.split(" ")[1]
        link = musiclibrary.music.get(song, None)
        if link:
            webbrowser.open(link)
            speak(f"Playing {song}")
        else:
            speak("Sorry, I couldn't find that song.")
    else:
        speak("Sorry, I didn't understand that command.")

if __name__ == "__main__":
    speak("Initializing Jarvis...")
    while True:
        with sr.Microphone() as source:
            print("Listening for wake word 'Jarvis'...")
            recognizer.adjust_for_ambient_noise(source, duration=1)  # Reduce background noise
            
            try:
                audio = recognizer.listen(source, timeout=7, phrase_time_limit=5)
                command = recognizer.recognize_google(audio)
                print(f"Wake word heard: {command}")  # Debugging print

                if any(word in command.lower() for word in ["jarvis", "jervis", "service"]):
                    speak("Yes, how can I assist you?")

                    print("Listening for command...")
                    audio = recognizer.listen(source, timeout=10, phrase_time_limit=7)
                    command = recognizer.recognize_google(audio)
                    print(f"Command received: {command}")  # Debugging print

                    processCommand(command)
            except sr.UnknownValueError:
                print("Sorry, I couldn't understand that.")
            except sr.RequestError as e:
                print(f"Could not request results from Google Speech Recognition service; {e}")
            except Exception as e:
                print(f"Error: {e}")
