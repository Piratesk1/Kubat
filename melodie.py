hraje = [0]

def animace_pirati():
    while hraje[0] == 1:
        # 1. Pirátská lebka
        basic.show_leds("""
            . # # # .
            # . # . #
            # # # # #
            . # # # .
            . # . # .
            """)
        if hraje[0] != 1:
            break

        # 2. Zkřížené meče
        basic.show_leds("""
            # . . . #
            . # . # .
            . . # . .
            . # . # .
            # . # . #
            """)
        if hraje[0] != 1:
            break

        # 3. Pirátská loď
        basic.show_leds("""
            . . # . .
            . # # # .
            . . # . .
            # # # # #
            . # # # .
            """)
        if hraje[0] != 1:
            break

        # 4. Mořské vlny (1. fáze)
        basic.show_leds("""
            . . . . .
            . # . # .
            # . # . #
            . # . # .
            # . # . #
            """)
        if hraje[0] != 1:
            break

        # 5. Mořské vlny (2. fáze)
        basic.show_leds("""
            . . . . .
            # . # . #
            . # . # .
            # . # . #
            . # . # .
            """)
        if hraje[0] != 1:
            break

        # 6. Kotva
        basic.show_leds("""
            . . # . .
            . # # # .
            . . # . .
            # . # . #
            . # # # .
            """)
        if hraje[0] != 1:
            break

        # 7. Kompas
        basic.show_leds("""
            . . # . .
            . # . # .
            # . # . #
            . # . # .
            . . # . .
            """)
        if hraje[0] != 1:
            break

        # 8. Kormidlo
        basic.show_leds("""
            # . # . #
            . # # # .
            # # . # #
            . # # # .
            # . # . #
            """)
        if hraje[0] != 1:
            break

        # 9. Ostrov s palmou
        basic.show_leds("""
            . # . # .
            # # # # #
            . . # . .
            . # # # .
            # # # # #
            """)
        if hraje[0] != 1:
            break

        # 10. Křížek označuje poklad
        basic.show_leds("""
            # . . . #
            . # . # .
            . . # . .
            . # . # .
            # . . . #
            """)
        if hraje[0] != 1:
            break

        # 11. Truhla s pokladem
        basic.show_leds("""
            . # # # .
            # # # # #
            # . # . #
            # # # # #
            # # # # #
            """)
        if hraje[0] != 1:
            break

        # 12. Velký diamant
        basic.show_leds("""
            . # # # .
            # # # # #
            . # # # .
            . . # . .
            . . . . .
            """)

def animace_indy():
    while hraje[0] == 2:
        # 1. Klobouk (Fedora)
        basic.show_leds("""
            . . . . .
            . # # # .
            . # # # .
            # # # # #
            . . . . .
            """)
        if hraje[0] != 2:
            break

        # 2. Bič (1. fáze)
        basic.show_leds("""
            # . . . .
            . # . . .
            . . # # .
            . . . . #
            . . # # .
            """)
        if hraje[0] != 2:
            break

        # 3. Bič (2. fáze)
        basic.show_leds("""
            # . . . .
            . # . . .
            . . # . .
            . . . # #
            . . # . .
            """)
        if hraje[0] != 2:
            break

        # 4. Zlatý idol
        basic.show_leds("""
            . # # # .
            . # . # .
            . # # # .
            # # # # #
            . # . # .
            """)
        if hraje[0] != 2:
            break

        # 5. Pochodeň (plamen 1)
        basic.show_leds("""
            . . # . .
            . # # # .
            . . # . .
            . . # . .
            . . # . .
            """)
        if hraje[0] != 2:
            break

        # 6. Pochodeň (plamen 2)
        basic.show_leds("""
            . # . # .
            . # # . .
            . . # . .
            . . # . .
            . . # . .
            """)
        if hraje[0] != 2:
            break

        # 7. Pyramida / Chrám
        basic.show_leds("""
            . . # . .
            . # # # .
            # # . # #
            # # . # #
            # # # # #
            """)
        if hraje[0] != 2:
            break

        # 8. Valící se balvan
        basic.show_leds("""
            . # # # .
            # # # # #
            # # # # #
            # # # # #
            . # # # .
            """)
        if hraje[0] != 2:
            break

        # 9. Křížek X na mapě
        basic.show_leds("""
            # . . . #
            . # . # .
            . . # . .
            . # . # .
            # . . . #
            """)
        if hraje[0] != 2:
            break

        # 10. Kompas
        basic.show_leds("""
            . . # . .
            . # . # .
            # . # . #
            . # . # .
            . . # . .
            """)
        if hraje[0] != 2:
            break

        # 11. Svatý grál
        basic.show_leds("""
            # . . . #
            # # # # #
            . # # # .
            . . # . .
            . # # # .
            """)
        if hraje[0] != 2:
            break

        # 12. Vzácný diamant
        basic.show_leds("""
            . # # # .
            # # # # #
            . # # # .
            . . # . .
            . . . . .
            """)

def animace_mi():
    while hraje[0] == 3:
        # 1. Zaměřovač
        basic.show_leds("""
            . . # . .
            . # . # .
            # . # . #
            . # . # .
            . . # . .
            """)
        if hraje[0] != 3:
            break

        # 2. Bomba s doutnákem (1. fáze)
        basic.show_leds("""
            . . . # #
            . . # . .
            . # # # .
            # # # # #
            . # # # .
            """)
        if hraje[0] != 3:
            break

        # 3. Bomba s jiskrou (2. fáze)
        basic.show_leds("""
            . . # . #
            . . # . .
            . # # # .
            # # # # #
            . # # # .
            """)
        if hraje[0] != 3:
            break

        # 4. Výbuch (1. fáze)
        basic.show_leds("""
            . . . . .
            . # . # .
            . . # . .
            . # . # .
            . . . . .
            """)
        if hraje[0] != 3:
            break

        # 5. Výbuch (2. fáze)
        basic.show_leds("""
            # . # . #
            . # # # .
            # # # # #
            . # # # .
            # . # . #
            """)
        if hraje[0] != 3:
            break

        # 6. Laserové paprsky (šikmé)
        basic.show_leds("""
            # . . . #
            . # . # .
            . . # . .
            . # . # .
            # . . . #
            """)
        if hraje[0] != 3:
            break

        # 7. Laserové paprsky (kříž)
        basic.show_leds("""
            . . # . .
            . . # . .
            # # # # #
            . . # . .
            . . # . .
            """)
        if hraje[0] != 3:
            break

        # 8. Tajný kufřík
        basic.show_leds("""
            . # # # .
            # # # # #
            # . # . #
            # # # # #
            # # # # #
            """)
        if hraje[0] != 3:
            break

        # 9. Visací zámek
        basic.show_leds("""
            . # # # .
            . # . # .
            # # # # #
            # # . # #
            # # # # #
            """)
        if hraje[0] != 3:
            break

        # 10. Radar
        basic.show_leds("""
            . # # # .
            # . # . #
            # . # # #
            # . . . #
            . # # # .
            """)
        if hraje[0] != 3:
            break

        # 11. Špionážní brýle
        basic.show_leds("""
            . . . . .
            # # . # #
            # # # # #
            . . . . .
            . . . . .
            """)
        if hraje[0] != 3:
            break

        # 12. Vrtulník
        basic.show_leds("""
            # # # # #
            . . # . .
            . # # # .
            # # # # #
            . . # . .
            """)

def on_button_pressed_a():
    if hraje[0] != 0:
        return
    hraje[0] = 1
    control.in_background(animace_pirati)

    music.set_volume(170)
    e = 145
    q = e * 2
    dq = e * 3
    dh = e * 6

    music.play_tone(440, e)
    music.play_tone(523, e)

    for r in range(2):
        music.play_tone(587, q - 20)
        music.rest(20)
        music.play_tone(587, e)
        music.rest(e)
        music.play_tone(587, e)
        music.play_tone(659, e)

        music.play_tone(698, q - 20)
        music.rest(20)
        music.play_tone(698, e)
        music.rest(e)
        music.play_tone(698, e)
        music.play_tone(784, e)

        music.play_tone(659, q - 20)
        music.rest(20)
        music.play_tone(659, e)
        music.play_tone(587, e)
        music.play_tone(523, e - 20)
        music.rest(20)
        music.play_tone(523, e)

        music.play_tone(587, dq)
        music.rest(e)
        music.play_tone(440, e)
        music.play_tone(523, e)

        music.play_tone(587, q - 20)
        music.rest(20)
        music.play_tone(587, e)
        music.rest(e)
        music.play_tone(587, e)
        music.play_tone(659, e)

        music.play_tone(698, q - 20)
        music.rest(20)
        music.play_tone(698, e)
        music.rest(e)
        music.play_tone(698, e)
        music.play_tone(784, e)

        music.play_tone(659, q - 20)
        music.rest(20)
        music.play_tone(659, e)
        music.play_tone(587, e)
        music.play_tone(523, e)
        music.play_tone(587, e - 20)

        music.rest(20)
        music.play_tone(587, dq - 20)
        music.rest(e)
        music.play_tone(440, e)
        music.play_tone(523, e)

        music.play_tone(587, q - 20)
        music.rest(20)
        music.play_tone(587, e)
        music.rest(e)
        music.play_tone(587, e)
        music.play_tone(698, e)

        music.play_tone(784, q - 20)
        music.rest(20)
        music.play_tone(784, e)
        music.rest(e)
        music.play_tone(784, e)
        music.play_tone(880, e)

        music.play_tone(932, q - 20)
        music.rest(20)
        music.play_tone(932, e)
        music.play_tone(880, e)
        music.play_tone(784, e)
        music.play_tone(880, e)

        music.play_tone(587, dq)
        music.rest(e)
        music.play_tone(587, e)
        music.play_tone(659, e)

        music.play_tone(698, q - 20)
        music.rest(20)
        music.play_tone(698, e)
        music.play_tone(784, q)
        music.play_tone(880, e)

        music.play_tone(587, dq)
        music.rest(e)
        music.play_tone(587, e)
        music.play_tone(698, e)

        if r == 0:
            music.play_tone(659, q - 20)
            music.rest(20)
            music.play_tone(659, e)
            music.play_tone(698, e)
            music.play_tone(587, e)
            music.play_tone(659, e - 20)

            music.rest(20)
            music.play_tone(659, dq - 20)
            music.rest(e)
            music.play_tone(440, e)
            music.play_tone(523, e)
        else:
            music.play_tone(659, q - 20)
            music.rest(20)
            music.play_tone(659, e)
            music.play_tone(587, e)
            music.play_tone(554, e)
            music.play_tone(587, e - 20)

            music.rest(20)
            music.play_tone(587, dq - 20)
            music.rest(dq)

    music.play_tone(587, dh)
    music.play_tone(659, dh)

    music.play_tone(698, q - 20)
    music.rest(20)
    music.play_tone(698, e)
    music.play_tone(784, e)
    music.play_tone(880, e)
    music.play_tone(784, e)

    music.play_tone(698, e)
    music.play_tone(659, e)
    music.play_tone(587, e)
    music.play_tone(659, q)
    music.play_tone(698, e)

    music.play_tone(587, dh)
    music.play_tone(659, dh)

    music.play_tone(698, dq)
    music.play_tone(784, dq)
    music.play_tone(880, dh - 20)
    music.rest(20)

    music.play_tone(880, q)
    music.play_tone(932, e)
    music.play_tone(880, e)
    music.play_tone(784, e)
    music.play_tone(698, e)

    music.play_tone(784, q)
    music.play_tone(880, e)
    music.play_tone(784, e)
    music.play_tone(698, e)
    music.play_tone(659, e)

    music.play_tone(698, q)
    music.play_tone(784, e)
    music.play_tone(698, e)
    music.play_tone(659, e)
    music.play_tone(587, e)

    music.play_tone(659, dq)
    music.play_tone(554, dq)
    music.play_tone(587, dh)

    hraje[0] = 0
    basic.show_leds("""
        . # # # .
        # . # . #
        # # # # #
        . # # # .
        . # . # .
        """)

def on_button_pressed_b():
    if hraje[0] != 0:
        return
    hraje[0] = 2
    control.in_background(animace_indy)

    music.set_volume(170)
    q = 460
    h = q * 2
    e = q // 2
    de = (q * 3) // 4
    s = q // 4
    dq = q + e

    # 1. část: hlavní motiv Indiana Jonese
    music.play_tone(330, de)
    music.play_tone(349, s)
    music.play_tone(392, q)
    music.play_tone(523, h + e)
    music.play_tone(294, de)
    music.play_tone(330, s)
    music.play_tone(349, h + q)

    music.play_tone(392, de)
    music.play_tone(440, s)
    music.play_tone(494, q)
    music.play_tone(698, h + e)
    music.play_tone(440, de)
    music.play_tone(494, s)
    music.play_tone(523, q)
    music.play_tone(587, q)
    music.play_tone(659, q)

    music.play_tone(330, de)
    music.play_tone(349, s)
    music.play_tone(392, q)
    music.play_tone(523, h + e)
    music.play_tone(587, de)
    music.play_tone(659, s)
    music.play_tone(698, h + q)

    music.play_tone(392, de - 20)
    music.rest(20)
    music.play_tone(392, s)
    music.play_tone(659, q)
    music.play_tone(587, de)
    music.play_tone(392, s)
    music.play_tone(659, q)
    music.play_tone(587, de)
    music.play_tone(392, s)
    music.play_tone(698, q)
    music.play_tone(659, de)
    music.play_tone(587, s)
    music.play_tone(523, h)

    # 2. část: dobrodružný přechod
    music.play_tone(330, de)
    music.play_tone(392, s)
    music.play_tone(349, h + e)
    music.play_tone(294, de)
    music.play_tone(349, s)
    music.play_tone(330, h + q - 20)
    music.rest(20)

    music.play_tone(330, de)
    music.play_tone(392, s)
    music.play_tone(349, h + e)
    music.play_tone(294, de)
    music.play_tone(349, s)
    music.play_tone(330, h + q)
    music.play_tone(392, q)

    music.play_tone(523, q)
    music.play_tone(659, dq)
    music.play_tone(587, e)
    music.play_tone(494, q)
    music.play_tone(587, de)
    music.play_tone(494, s)
    music.play_tone(392, h + q - 20)
    music.rest(20)
    music.play_tone(392, q)

    music.play_tone(523, q)
    music.play_tone(659, dq)
    music.play_tone(587, e)
    music.play_tone(494, q)
    music.play_tone(587, de)
    music.play_tone(494, s)
    music.play_tone(392, h)
    music.rest(q)

    # 3. část: vítězný návrat
    music.play_tone(330, de)
    music.play_tone(349, s)
    music.play_tone(392, q)
    music.play_tone(523, h + e)
    music.play_tone(294, de)
    music.play_tone(330, s)
    music.play_tone(349, h + q)

    music.play_tone(392, de)
    music.play_tone(440, s)
    music.play_tone(494, q)
    music.play_tone(698, h + e)
    music.play_tone(440, de)
    music.play_tone(494, s)
    music.play_tone(523, q)
    music.play_tone(587, q)
    music.play_tone(659, q)

    music.play_tone(330, de)
    music.play_tone(349, s)
    music.play_tone(392, q)
    music.play_tone(523, h + e)
    music.play_tone(587, de)
    music.play_tone(659, s)
    music.play_tone(698, h + q)

    music.play_tone(392, de - 20)
    music.rest(20)
    music.play_tone(392, s)
    music.play_tone(659, q)
    music.play_tone(587, de)
    music.play_tone(392, s)
    music.play_tone(659, q)
    music.play_tone(587, de)
    music.play_tone(392, s)
    music.play_tone(698, q)
    music.play_tone(659, de)
    music.play_tone(587, s)
    music.play_tone(523, h + q)

    hraje[0] = 0
    basic.show_leds("""
        . . . . .
        . # # # .
        . # # # .
        # # # # #
        . . . . .
        """)

def on_button_pressed_ab():
    if hraje[0] != 0:
        return
    hraje[0] = 3
    control.in_background(animace_mi)

    music.set_volume(170)
    e = 175

    # Úvod: basová linka v 5/4 rytmu
    music.play_tone(196, e * 3 - 25)
    music.rest(25)
    music.play_tone(196, e * 3)
    music.play_tone(233, e * 2)
    music.play_tone(262, e * 2)

    music.play_tone(196, e * 3 - 25)
    music.rest(25)
    music.play_tone(196, e * 3)
    music.play_tone(175, e * 2)
    music.play_tone(185, e * 2)

    music.play_tone(196, e * 3 - 25)
    music.rest(25)
    music.play_tone(196, e * 3)
    music.play_tone(233, e * 2)
    music.play_tone(262, e * 2)

    music.play_tone(196, e * 3 - 25)
    music.rest(25)
    music.play_tone(196, e * 3)
    music.play_tone(175, e * 2)

    # 1. část hlavní melodie
    music.play_tone(587, e)
    music.play_tone(466, e)
    music.play_tone(392, e * 6)
    music.rest(e * 2)

    music.play_tone(587, e)
    music.play_tone(466, e)
    music.play_tone(370, e * 6)
    music.rest(e * 2)

    music.play_tone(587, e)
    music.play_tone(466, e)
    music.play_tone(349, e * 6)
    music.rest(e * 2)

    music.play_tone(311, e)
    music.play_tone(349, e)

    # Basový přechod
    music.play_tone(196, e * 3 - 25)
    music.rest(25)
    music.play_tone(196, e * 3)
    music.play_tone(233, e * 2)
    music.play_tone(262, e * 2)

    music.play_tone(196, e * 3 - 25)
    music.rest(25)
    music.play_tone(196, e * 3)
    music.play_tone(175, e * 2)

    # 2. část hlavní melodie (vyšší poloha)
    music.play_tone(466, e)
    music.play_tone(392, e)
    music.play_tone(587, e * 6)
    music.rest(e * 2)

    music.play_tone(466, e)
    music.play_tone(392, e)
    music.play_tone(554, e * 6)
    music.rest(e * 2)

    music.play_tone(466, e)
    music.play_tone(392, e)
    music.play_tone(523, e * 6)
    music.rest(e * 2)

    music.play_tone(466, e)
    music.play_tone(523, e)

    # Závěr
    music.play_tone(196, e * 3 - 25)
    music.rest(25)
    music.play_tone(196, e * 3)
    music.play_tone(233, e * 2)
    music.play_tone(262, e * 2)
    music.play_tone(196, e * 4)

    hraje[0] = 0
    basic.show_leds("""
        . . # . .
        . # . # .
        # . # . #
        . # . # .
        . . # . .
        """)

input.on_button_pressed(Button.A, on_button_pressed_a)
input.on_button_pressed(Button.B, on_button_pressed_b)
input.on_button_pressed(Button.AB, on_button_pressed_ab)
