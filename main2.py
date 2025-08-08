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


def aiprocess(command):
    # Configure API Key
    genai.configure(api_key="AIzaSyBEdXqkG62Y2zE3mpwkUM4XGVoXLq-t7HM")

    # Initialize the model
    model = genai.GenerativeModel("gemini-pro")

    # Generate response
    response = model.generate_content(command)
    return response.text


def processCommand(command):
    command = command.lower()

    if "open google" in command:
        webbrowser.open("https://google.com")
    elif "open facebook" in command:
        webbrowser.open("https://facebook.com")
    elif "open youtube" in command:
        webbrowser.open("https://youtube.com")
    elif "open linkedin" in command:
        webbrowser.open("https://linkedin.com")
    elif command.startswith("play"):
        song = command.split(" ")[1]  
        link = musiclibrary.music.get(song, None)
        if link:
            webbrowser.open(link)
            speak(f"Playing {song}")
        else:
            speak("Sorry, I couldn't find that song.")
    elif "news" in command:
        r = requests.get(f"https://newsapi.org/v2/top-headlines?country=in&apiKey={news_api_key}")
        if r.status_code == 200:
            data = r.json()
            articles = data.get("articles", [])
            if articles:
                for article in articles[:5]:  # Limit to 5 headlines
                    speak(article["title"])
            else:
                speak("No news articles found.")
        else:
            speak("Sorry, I couldn't fetch the news.")
    else:
        output = aiprocess(command)
        speak(output)


if __name__ == "__main__":
    speak("Initializing Jarvis...")
    recognizer = sr.Recognizer()

    while True:
        with sr.Microphone() as source:
            print("Listening for wake word 'Jarvis'...")
            recognizer.adjust_for_ambient_noise(source, duration=1)
            
            try:
                audio = recognizer.listen(source, timeout=5, phrase_time_limit=3)
                command = recognizer.recognize_google(audio)
                print(f"Wake word heard: {command}")  

                if "jarvis" in command.lower():
                    speak("Yes, how can I assist you?")
                    
                    print("Listening for command...")
                    audio = recognizer.listen(source, timeout=5, phrase_time_limit=5)
                    command = recognizer.recognize_google(audio)
                    print(f"Command received: {command}")  

                    processCommand(command)
            except sr.UnknownValueError:
                print("Sorry, I couldn't understand that.")
            except sr.RequestError as e:
                print(f"Could not request results from Google Speech Recognition service; {e}")
            except Exception as e:
                print(f"Error: {e}")
