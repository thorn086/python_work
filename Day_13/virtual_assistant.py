import pyttsx3
import speech_recognition as sr
import pywhatkit
import pyjokes
import yfinance as yf
import webbrowser
import datetime
import wikipedia

#Hear microphone audio and convert to text
def convert_audio_to_text():

    #store audio in variable
    audio = sr.Recognizer()

    #set microphone
    with sr.Microphone() as source:

        #waittime for audio adjustments
        audio.adjust_for_ambient_noise(source, duration=.8)

        #report that recording has started
        print("Listening...")

        #save audio to variable
        audio_file = audio.listen(source)

        #Handle errors with saved errors
        try:
            #search on Google what it heard
            request = audio.recognize_google(audio_file, language="en-us")
            print(f"User said: {request}")
            return request
        except sr.UnknownValueError:
            print("Google could not understand audio")
            return "I am still waiting for you to say something"
        except sr.RequestError as e:
            print(f"Could not request results from Google service; {e}")
            return "I am still waiting for you to say something"
        except:
            print(f"Something went wrong")
            return "Oops! Something went wrong"
#speak the text
def speak(message):
    #start engine
    engine = pyttsx3.init()
    #deliver message in human voice
    engine.say(message)
    engine.runAndWait()
#Initial Creating from Assistant
def initial_greeting():
    speak("Hello, I am Cindy. Your virtual assistant. How can I help you?")
#inform Day of the week
def ask_day():
    day = datetime.datetime.today().strftime("%A")
    day_of_week = f"Today is {day}"
    speak(day_of_week)
#inform the current time
def ask_time():
    time = datetime.datetime.today().strftime("%I:%M %p")
    speak(f'The current time is {time}')

#Create the Request Center (Main Function)
def request_center():
    #activate the assistant
    initial_greeting()

    #Ending Program
    go_on = True

    while go_on:
        my_request = convert_audio_to_text().lower()
        if "youtube" in my_request:
            speak("Sure, I am opening Youtube now.")
            webbrowser.open("https://www.youtube.com")
            continue
        elif "open browser" in my_request:
            speak("Sure, I am opening your default browser now.")
            webbrowser.open("https://www.google.com")
            continue
        elif "what day is it" in my_request:
            ask_day()
            continue
        elif "what time is it" in my_request:
            ask_time()
            continue
        elif "do a wikipedia search" in my_request:
            speak("Absolutely, what would you like to search for?")
            search_term = convert_audio_to_text().lower()
            speak(f"Searching for {search_term} on Wikipedia. Is that correct?")
            my_request = convert_audio_to_text().lower()
            while "yes" not in my_request:
                speak("OK, tell me again what you would like to search for.")
                search_term = convert_audio_to_text().lower()
                speak(f"Searching for {search_term} on Wikipedia. Is that correct?")
                my_request = convert_audio_to_text().lower()
            
            speak(f"Searching for {search_term} on Wikipedia.")
            speak(wikipedia.summary(search_term, sentences=2))
            continue
        elif "do a google search" in my_request:
            speak("Absolutely, what would you like to search for?")
            search_term = convert_audio_to_text().lower()
            speak(f"Searching for {search_term} on Google. Is that correct?")
            my_request = convert_audio_to_text().lower()
            while "yes" not in my_request:
                speak("OK, tell me again what you would like to search for.")
                search_term = convert_audio_to_text().lower()
                speak(f"Searching for {search_term} on Google. Is that correct?")
                my_request = convert_audio_to_text().lower()
            
            speak(f"Searching for {search_term} on Google.")
            webbrowser.open(f"https://www.google.com/search?q={search_term}")   
            continue
        elif "play" in my_request:
            speak("What a great Idea! What video would you like me to show you on youTube?")
            pywhatkit.playonyt(convert_audio_to_text().lower())
            continue
        elif "tell me a joke" in my_request:
            speak(pyjokes.get_joke())
            continue
        elif "what is the stock price of" in my_request:
            stock_name = my_request.split("stock price of")[1].strip()
            stock_price = yf.Ticker(stock_name).info["currentPrice"]
            speak(f"The stock price of {stock_name} is {stock_price}")
            continue
        elif "thank you cindy that will be all" in my_request:
            speak("It was a pleasure to help you. Enjoy the rest of your day "
                  "as I am getting off of work. "
                  "Goodbye for now.")
            go_on = False
            continue




request_center()
