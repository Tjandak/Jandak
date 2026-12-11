melodie = [262, 330, 392, 440, 392, 330, 294, 262, 330, 392, 523, 494, 440, 392, 330]
delky = [2, 2, 2, 2, 2, 2, 2, 4, 2, 2, 3, 1, 2, 2, 4]
krok_ms = 160
bezi = False
stop = False

def hvezdy(faze: number):
    basic.clear_screen()
    x1 = (faze * 2) % 5
    x2 = (faze * 3 + 1) % 5
    led.plot_brightness(x1, 0, 255)
    led.plot_brightness(x2, 1, 140)

def vlak(pozice: number):
    for x in range(5):
        for y in range(2, 5):
            led.plot_brightness(x, y, 0)
    hlava = pozice % 5
    ocas = (pozice + 4) % 5
    led.plot_brightness(hlava, 3, 255)
    led.plot_brightness(ocas, 3, 110)
    led.plot_brightness(hlava, 4, 60)

def spust():
    global bezi, stop
    if bezi:
        return
    bezi = True
    stop = False

    basic.show_string("VLAK", 85)
    if stop:
        bezi = False
        return

    for i in range(len(melodie)):
        if stop:
            break
        hvezdy(i)
        vlak(i)
        delka_ton = delky[i] * krok_ms - 25
        if delka_ton < 40:
            delka_ton = 40
        music.play_tone(melodie[i], delka_ton)
        basic.pause(25)

    if not stop:
        basic.show_icon(IconNames.HAPPY)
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
