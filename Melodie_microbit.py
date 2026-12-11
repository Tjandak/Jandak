# We Wish You a Merry Christmas (delsi verze) pro MakeCode micro:bit - Python
melodie = [
    # 1. cast: We wish you a Merry Christmas (3x) + And a Happy New Year
    262,
    349, 349, 392, 349, 330,
    294, 294, 294,
    392, 392, 440, 392, 349,
    330, 262, 262,
    440, 440, 466, 440, 392,
    349, 294, 262, 262,
    294, 392, 330, 349,

    # 2. cast: Good tidings we bring to you and your kin
    262,
    349, 349, 349,
    330, 330,
    349, 330, 294,
    262,
    392, 440, 392, 349,
    523, 262, 262, 262,
    294, 392, 330, 349,

    # 3. cast: Zaver - We wish you a Merry Christmas...
    262,
    349, 349, 392, 349, 330,
    294, 294, 294,
    392, 392, 440, 392, 349,
    330, 262, 262,
    440, 440, 466, 440, 392,
    349, 294, 262, 262,
    294, 392, 330, 349
]

delky = [
    # 1. cast
    2,
    2, 1, 1, 1, 1,
    2, 2, 2,
    2, 1, 1, 1, 1,
    2, 2, 2,
    2, 1, 1, 1, 1,
    2, 2, 1, 1,
    2, 2, 2, 4,

    # 2. cast
    2,
    2, 2, 2,
    4, 2,
    2, 2, 2,
    4,
    2, 2, 2, 2,
    2, 2, 1, 1,
    2, 2, 2, 4,

    # 3. cast
    2,
    2, 1, 1, 1, 1,
    2, 2, 2,
    2, 1, 1, 1, 1,
    2, 2, 2,
    2, 1, 1, 1, 1,
    2, 2, 1, 1,
    2, 2, 2, 5
]

krok_ms = 200
bezi = False
stop = False

def vanocni_stromecek(faze: number):
    basic.clear_screen()
    # Blikajici hvezda na spicce
    led.plot_brightness(2, 0, 255 if faze % 2 == 0 else 110)

    # Koruna stromecku
    led.plot_brightness(1, 1, 85)
    led.plot_brightness(2, 1, 85)
    led.plot_brightness(3, 1, 85)

    for x in range(5):
        led.plot_brightness(x, 2, 85)
        led.plot_brightness(x, 3, 85)

    # Kmen stromecku
    led.plot_brightness(2, 4, 140)

    # Stridave blikajici ozdoby ve 3 fazich
    stav = faze % 3
    if stav == 0:
        led.plot_brightness(1, 2, 255)
        led.plot_brightness(3, 3, 255)
        led.plot_brightness(2, 1, 255)
    elif stav == 1:
        led.plot_brightness(3, 2, 255)
        led.plot_brightness(1, 3, 255)
        led.plot_brightness(0, 3, 255)
    else:
        led.plot_brightness(2, 2, 255)
        led.plot_brightness(4, 3, 255)
        led.plot_brightness(1, 1, 255)

def spust():
    global bezi, stop
    if bezi:
        return
    bezi = True
    stop = False

    basic.show_string("XMAS", 75)
    if stop:
        bezi = False
        return

    for i in range(len(melodie)):
        if stop:
            break
        vanocni_stromecek(i)
        delka_ton = delky[i] * krok_ms - 30
        if delka_ton < 40:
            delka_ton = 40
        music.play_tone(melodie[i], delka_ton)
        basic.pause(30)

    if not stop:
        basic.show_icon(IconNames.HEART)
        basic.pause(1200)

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
