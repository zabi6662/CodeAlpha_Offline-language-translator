import pyttsx3

engine = pyttsx3.init()
engine.say("Hello Zohaib, this is offline text to speech test. I like coffee. It's a nice day.")
engine.runAndWait()
# run: python test_tts.py
