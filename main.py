import speech_recognition as sr
import webbrowser
import pyttsx3
import musiclibrary
import requests
import google.generativeai as genai

recognizer = sr.Recognizer()
engine = pyttsx3.init()
newapi="1e7facd313a74f44aec3a73fea3fcc79"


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


def processCommand(c):
      if "opengoogle" in c.lower():
            webbrowser.open("https://google.com")
      elif "openfacebook" in c.lower():
            webbrowser.open("https://facebook.com")
      elif "openyoutube" in c.lower():
            webbrowser.open("https://youtube.com")
      elif "openlinkedin" in c.lower():
            webbrowser.open("https://linkedin.com")
      elif c.lower().startswith("play"):
            song = c.lower().split(" ")[1]  
            link = musiclibrary.music[song]
            webbrowser.open(link)
      elif "news" in c.lower():
            r=requests.get(f"https://newsapi.org/v2/top-headlines?country=in&apiKey={newapi}")
            if r.status_code == 200:
                  # Convert response to JSON
                  data = r.json()  

                  # Extract the Articles
                  articles = data.get("articles", []) 

                  # Print the headlines
                  for article in articles:
                        speak(article['Title'])

      else :
            # Let the genai handle the request 
            output = aiprocess(c)
            speak(output)



if __name__ == "__main__":
      speak("Initializing Jarvis...")
      while True:
            # Listen for the wake word " jarvis"
            # obtain audio from the microphone
            r = sr.Recognizer()
           
            print("recognizing...")
            with sr.Microphone() as source:
                  print("Listening for wake word 'Jarvis'...")
                  r.adjust_for_ambient_noise(source, duration=1)  # Helps with noisy environments
                  try:
                        audio = r.listen(source, timeout=5, phrase_time_limit=3)
                        command = r.recognize_google(audio)
                        print(f"Wake word heard: {command}")  # Debugging print

                        if command.lower() == "jarvis":
                              speak("Yes, how can I assist you?")
                              
                              with sr.Microphone() as source:
                                    print("Listening for command...")
                                    audio = r.listen(source, timeout=5, phrase_time_limit=5)
                                    command = r.recognize_google(audio)
                                    print(f"Command received: {command}")  # Debugging print
                              
                              processCommand(command)
                  except sr.UnknownValueError:
                        print("Sorry, I couldn't understand that.")
                  except sr.RequestError as e:
                        print(f"Could not request results from Google Speech Recognition service; {e}")

