import speech_recognition as sr
from hugchat import hugchat
import pyttsx3

# initialize the text to speech engine
engine = pyttsx3.init()

# Converts text into spoken words and lets voice assistant talk back to the user
def speak(text):
    voices = engine.getProperty('voices')
    engine.setProperty('rate', 140)
    engine.say(text)
    engine.runAndWait()

# The listen function takes input from user through the microphone and converts it to text
def listen():
    recognizer = sr.Recognizer()
    with sr.Microphone() as source:
        print("Listening...")
        recognizer.adjust_for_ambient_noise(source, duration=1)
        audio = recognizer.listen(source)
        try:
            query = recognizer.recognize_sphinx(audio)
            print(f"You said: {query}")
            return query.lower()
        except sr.UnknownValueError:
            print("Sorry, I didn't catch that.")
            return None

def chatBot(query):
    try:
        chatbot = hugchat.ChatBot(cookie_path='cookies.json')
        response = chatbot.chat(query)
        responseStr = str(response)
        max_length = 40
        if len(responseStr) > max_length:
            responseStr = responseStr[:150] + "..."
        print("Voice Assistant says:", responseStr)
        return str(responseStr).strip() if response else "I'm sorry, I don't have an answer."
    except Exception as e:
        print(f"Error in chatBot: {e}")
        return "An error occurred while processing your request."

# Main loop to handle continuous interaction
def main():
    try:
        while True:
            userInput = listen()
            if userInput is None:
                continue

            if "stop" in userInput:
                speak("Goodbye!")
                print("Goodbye!")
                break

            bot_response = chatBot(userInput)

            # Speak the bot's response
            if bot_response:
                speak(bot_response)
            else:
                print("No valid response from chatbot to speak.")
    except Exception as e:
        print(f"An error occurred: {e}")
        speak("I'm sorry, something went wrong.")

# Run the program
main()