from pynput.keyboard import Key, Controller
import time
import random

kb = Controller()

text = {
  0: "Script has run into an error, please wait until maintenance comes and fixes it!",
  1: "💅✨ DrOgE WOrSt ✨💅",
  2: "Bobi Bobbert~",
  3: "Bobi boy",
  4: "Boey"
}

def Repeating():
  while True:
    r = random.randint(0, 20)
    t = 0
    if r <= 8:
      t = 1
    elif r <= 12:
      t = 2
    elif r <= 16:
      t = 3
    elif r <= 20:
      t = 4
    
    for l in text[t]:
      kb.type(l)
    time.sleep(5)

Repeating()
