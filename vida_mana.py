import pyautogui
import keyboard

# Left: 1766, Top: 279, Width: 92, Height: 11
# Left: 11, Top: 4, Width: 769, Height: 13
#(192, 64, 64)

#MANA
#Left: 788, Top: 3, Width: 769, Height: 13
#Left: 1766, Top: 294, Width: 93, Height: 8
#(101, 98, 240)

LIFE_REGION = (1766,279,92,5)
LIFE_COLOR = (192, 64, 64)

MANA_REGION = (1766,294,92,5)
MANA_COLOR = (101, 98, 240)
WIDTH = 92

def calculate_width(percent):
   return int(WIDTH * percent / 100)

def pixel_mathes_color(region, percent,color):
   result_percent = calculate_width(percent)
   x = region[0] + result_percent
   y = region[1] + region[3]
   return pyautogui.pixelMatchesColor(int(x),int(y),color,10)

def manager_suplies(event):
   while not event.is_set():
    if not pixel_mathes_color(LIFE_REGION, 30, LIFE_COLOR):
        print("VIDA 30")
        pyautogui.press("F1")
    if event.is_set(): return 
    else:
        if not pixel_mathes_color(LIFE_REGION, 60, LIFE_COLOR):
            print("vida 60")
            pyautogui.press("F3")
        if event.is_set(): return 
        if not pixel_mathes_color(MANA_REGION, 70, MANA_COLOR):
            print("MANA")
            pyautogui.press("F2")