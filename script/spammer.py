from pynput.keyboard import Key, Controller
import pyperclip
import time
import random

kb = Controller()

text = {
  0: "Script has run into an error, please wait until maintenance comes and fixes it!",
  1: "💅✨ DrOgE WOrSt ✨💅",
  2: "Bobi Babbert~",
  3: "Bobi Boy",
  4: "Boey",
  5: "Boey Boy"
}

def Repeating():
  while True:
    r = random.randint(0, 24)
    t = 0
    if r <= 8:
      t = 1
    elif r <= 12:
      t = 2
    elif r <= 16:
      t = 3
    elif r <= 20:
      t = 4
    elif r <= 24:
      t = 5
    
    pyperclip.copy(text[t])
    kb.press(Key.ctrl)
    kb.press("v")
    kb.release("v")
    kb.release(Key.ctrl)
    kb.press(Key.enter)
    kb.release(Key.enter)
    time.sleep(5)

Repeating()
