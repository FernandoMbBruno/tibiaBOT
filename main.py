import pynput
import pyautogui
import threading

pyautogui.ImageNotFoundException(False)


start = False
def key_code(key):
    global start
    if key == pynput.keyboard.Key.delete:
        print("Bot Encerrando")
        return False
    
    if hasattr(key, 'char') and key.char == 'f':
        if not start:
            print("Iniciando Rotação")
            start = True
        else:
            start = False
            print("Encerrando")

    if hasattr(key, 'char') and key.char == 'r':
        return 

with pynput.keyboard.Listener(on_press=key_code) as listener:
    listener.join()
