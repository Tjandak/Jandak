# Indiana Jones (The Raiders March - John Williams) - MakeCode Python
melodie = [
    # 1. cast: Slavny hlavni motiv (E - F - G - C... D - E - F...)
    330, 349, 392, 523,
    294, 330, 349,
    392, 440, 494, 698,
    440, 494, 523, 587, 659,

    # 2. cast: Pokracovani tematu
    330, 349, 392, 523,
    587, 659, 698,
    392, 392, 659, 587, 392,
    659, 587, 392, 659, 587, 392, 523,

    # 3. cast: Zaver (B-cast / hrdinske finale)
    330, 392, 349, 294, 330, 392, 349, 294,
    330, 392, 349, 294, 523,
    330, 349, 392, 523,
    294, 330, 349,
    392, 440, 494, 698, 523
]

delky = [
    # 1. cast (tečkovany rytmus pochodu)
    3, 1, 2, 6,
    3, 1, 8,
    3, 1, 2, 6,
    3, 1, 3, 3, 4,

    # 2. cast
    3, 1, 2, 6,
    3, 1, 8,
    3, 1, 4, 3, 1,
    4, 3, 1, 4, 3, 1, 6,

    # 3. cast
    2, 2, 3, 1, 2, 2, 3, 1,
    2, 2, 3, 1, 6,
    3, 1, 2, 6,
    3, 1, 8,
    3, 1, 2, 6, 8
]

krok_ms = 115
bezi = False
stop = False

def indy_animace(krok: number, ton: number):
    basic.clear_screen()
    if krok % 2 == 0:
        # Klobouk (Fedora) na displeji 5x5
        led.plot_brightness(1, 1, 200)
        led.plot_brightness(2, 1, 255)
        led.plot_brightness(3, 1, 200)
        led.plot_brightness(1, 2, 255)
        led.plot_brightness(2, 2, 255)
        led.plot_brightness(3, 2, 255)
        # Krempa klobouku
        for x in range(5):
            led.plot_brightness(x, 3, 255)
    else:
        # Prasknuti bicem pres uhlopricku podle vysky tonu
        led.plot_brightness(0, 4, 120)
        led.plot_brightness(1, 3, 160)
        led.plot_brightness(2, 2, 200)
        led.plot_brightness(3, 1, 230)
        if ton >= 523:
            led.plot_brightness(4, 0, 255)

def spust():
    global bezi, stop
    if bezi:
        return
    bezi = True
    stop = False

    basic.show_string("INDY", 70)
    if stop:
        bezi = False
        return

    for i in range(len(melodie)):
        if stop:
            break
        indy_animace(i, melodie[i])
        delka_ton = delky[i] * krok_ms - 25
        if delka_ton < 35:
            delka_ton = 35
        music.play_tone(melodie[i], delka_ton)
        basic.pause(25)

    if not stop:
        basic.show_icon(IconNames.YES)
        basic.pause(1000)

    basic.clear_screen()
    bezi = False

def on_button_pressed_a():
    spust()
input.on_button_pressed(Button.A, on_button_pressed_a)

def on_button_pressed_b():
    global bezi, stop
    stop = True
    music.stop_all_sounds()
    basic.clear_screen()
    bezi = False
input.on_button_pressed(Button.B, on_button_pressed_b)

spust()
