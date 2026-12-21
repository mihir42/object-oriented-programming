import cowsay
import pyttsx3 

say = input("say: ")
engine = pyttsx3.init()

engine.say(say)
cowsay.cow(say)

engine.runAndWait()
