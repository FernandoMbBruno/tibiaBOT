import pynput
import pyautogui
import threading

from vida_mana import manager_suplies

pyautogui.useImageNotFoundException(False)


REGION_SCREEN = (638,348,256,218)
#Left: 1572, Top: 446, Width: 20, Height: 5
REGION_BATTLE = (1568,416,159,63)
REGION_BATTLE_TARGET = (1572,446,20,5)
# REGION_BATTLE_TARGET = (1572,430,18,4)

REGION_MAP = (1747,2,115,112)
LIST_HOTKEY_ATTACK = [{"hotkey": 'F4', "delay": 2}, {"hotkey": 'F5', "delay": 8}]
LIST_CAVE_ROTATE_TIME = [{"swampling": "10"}]
start = False
star_loot = False
start_hunt = False



import time

def swampling_hunt():
    stairs = pyautogui.locateOnScreen('caves/swampling_troll/swampling_troll_first_floor.png', confidence=0.8)

    if stairs:
        print("Achou escada")
        x, y = pyautogui.center(stairs)
        pyautogui.moveTo(x, y)
        pyautogui.click()
        time.sleep(2)

        # lista de marks na ordem do caminho
        marks = [
            ("marks/mark3.png", 0.8),
            ("marks/mark2.png", 0.8),
            ("marks/mark1.png", 0.8),
            ("marks/mark4.png", 0.8),
        ]

        while not event_swampling_hunt.is_set():
            for mark_file, conf in marks:
                mark = pyautogui.locateOnScreen(mark_file, confidence=conf, region=REGION_MAP)
                if mark:
                    name = mark_file.split("/")[-1].replace(".png", "")
                    print(f"Indo para {name}")
                    x, y = pyautogui.center(mark)
                    pyautogui.moveTo(x, y)
                    pyautogui.press("ESC")
                    pyautogui.click()
                    # espera 15s no ponto
                    time.sleep(18)
                    melee_attack2()
                    time.sleep(30)

            # depois que passa por todos, recomeça a rota


def hole_down():
    hole = pyautogui.locateOnScreen('sprites/hole_down.png',confidence=0.8)
    if hole:
        x,y = pyautogui.center(hole)
        pyautogui.moveTo(x,y)
        pyautogui.click()
        pyautogui.sleep(5)

def hole_up():
    hole = pyautogui.locateOnScreen('sprites/hole_up.png',confidence=0.8)
    if hole:
        x,y = pyautogui.center(hole)
        pyautogui.moveTo(x,y)
        pyautogui.click()
        pyautogui.sleep(5)

def rotate_skills():
    while not event_rotate_skills.is_set():
        for attack in LIST_HOTKEY_ATTACK:
            if event_rotate_skills.is_set(): return
            pyautogui.press(attack["hotkey"])
            pyautogui.sleep(attack["delay"])

import time

def get_loot():
    alive_images = [
        'monsters/valkyrie.png',
        'monsters/swamp_troll2.png',

    ]

    dead_images = [
        'monsters/Dead_Swamp_Troll1.png',
    ]

    looted_positions = {}  # dict: (x,y) -> timestamp do último loot
    LOOT_TIMEOUT = 5  # segundos antes de permitir loot novamente

    while not event_get_loot.is_set():
        # procurar qualquer monstro vivo
        pos_alive = None
        for img in alive_images:
            pos_alive = pyautogui.locateOnScreen(img, confidence=0.5, region=REGION_SCREEN)
            if pos_alive is not None:
                print(f"Encontrou monstro vivo: {img}")
                center = pyautogui.center(pos_alive)
                pyautogui.moveTo(center)
                pyautogui.click(button="right")
                pyautogui.sleep(1)
                break

        if pos_alive is not None:
            continue

        # procurar qualquer monstro morto
        pos_dead = None
        for img in dead_images:
            pos_dead = pyautogui.locateOnScreen(img, confidence=0.7, region=REGION_SCREEN)
            if pos_dead is not None:
                center = pyautogui.center(pos_dead)
                now = time.time()

                # checar se já foi looteado recentemente
                recently_looted = False
                for (x, y), last_time in list(looted_positions.items()):
                    if abs(center[0]-x) < 10 and abs(center[1]-y) < 10:
                        if now - last_time < LOOT_TIMEOUT:
                            recently_looted = True
                            print("Ignorando corpo (já looteado há pouco).")
                        else:
                            looted_positions[(x, y)] = now  # atualiza tempo
                        break

                if not recently_looted:
                    print(f"Encontrou corpo morto novo: {img}")
                    pyautogui.moveTo(center)
                    pyautogui.click(button="right")
                    looted_positions[center] = now  # salva posição com tempo
                break

        if pos_dead is None:
            print("Não encontrou nada")

def check_battle():
    return pyautogui.locateOnScreen('battle/battle_list.png',confidence=0.8, region=REGION_BATTLE)

def melee_attack():
    while not event_melee_attack.is_set():
        is_battle = check_battle()
        if is_battle == None:
            pyautogui.press("space")
            while pyautogui.locateOnScreen("battle/battle_red.png", region=REGION_BATTLE_TARGET) != None:
                print("esperando Monstro morrer")
        print("Procurando monstro")
        

def melee_attack2(timeout=15):
    start = time.time()
    while time.time() - start < timeout:
        is_battle = check_battle()
        if is_battle is None:
            print(is_battle)
            pyautogui.press("space")
            while pyautogui.locateOnScreen("battle/battle_red.png", region=REGION_BATTLE_TARGET) is not None:
                print("Esperando monstro morrer...")
                time.sleep(0.5)  # evita travar CPU
        else:
            print("Procurando monstro...")
        time.sleep(0.5)                                
  

def key_code(key):
    global start, star_loot, start_hunt
    if key == pynput.keyboard.Key.delete:
        print("Bot Encerrando")    
        return False
    
    if hasattr(key, 'char') and key.char == 'f':
        if not start:
            print("Iniciando Rotação")
            start = True
            global th_melee_attack, event_melee_attack,th_rotate_skills, event_rotate_skills,th_suplies, event_suplies 
            #Events
            event_melee_attack = threading.Event()
            event_rotate_skills = threading.Event()
            event_suplies = threading.Event()
            #Threads
            th_rotate_skills = threading.Thread(target=rotate_skills)
            th_melee_attack = threading.Thread(target=melee_attack)
            th_suplies = threading.Thread(target=manager_suplies, args=(event_suplies, ))
            th_melee_attack.start()
            th_rotate_skills.start()
            th_suplies.start()

        else:
            start = False
            event_rotate_skills.set()
            event_melee_attack.set() 
            th_rotate_skills.join()
            th_melee_attack.join()
            print("Encerrando")

    if hasattr(key, 'char') and key.char == 'r':
        if not star_loot:
            print("Iniciando Loot")
            star_loot = True
            global th_get_loot, event_get_loot
            event_get_loot = threading.Event()
            th_get_loot = threading.Thread(target=get_loot)
            th_get_loot.start()
        else:
            star_loot = False
            event_get_loot.set()
            th_get_loot.join()
            print("Encerrando Loot")

    if hasattr(key, 'char') and key.char == 'i':
        if not start_hunt:
            print("Iniciando Hunt")
            start_hunt = True
            global th_swampling_hunt, event_swampling_hunt
            event_swampling_hunt = threading.Event()
            th_swampling_hunt = threading.Thread(target=swampling_hunt)
            th_swampling_hunt.start()

        else:
            start_hunt = False
            event_swampling_hunt.set()
            th_swampling_hunt.join()
            print("Encerrando a Hunt")

with pynput.keyboard.Listener(on_press=key_code) as listener:
    listener.join()
