from picozero import Button, LED, Speaker, pico_led
from time import sleep
import random

game_over = False

led_pico = pico_led.on()
speed = 0.3

buzzer = Speaker(16)
colours = ["Red", "Green", "Blue", "Yellow"]
leds = {
    "Red" : LED(6),
    "Green" : LED(7),
    "Blue" : LED(8),
    "Yellow" : LED(9),
}

buttons = {

    "Red" : Button(12),
    "Green" : Button(13),
    "Blue" : Button(14),
    "Yellow" : Button(15),
}
tones = {
    "Red" : 523,
    "Green" : 587,
    "Blue" : 659,
    "Yellow" : 698,
}

def CheckInput():
    while True:
        for name, button in buttons.items():
            if button.is_active:
                while button.is_active:
                    leds[name].on()
                    buzzer.freq = tones[name]
                    buzzer.on()
                    sleep(0.4)
                    
                leds[name].off()
                buzzer.off()
                sleep(0.1)
                return name
            sleep(0.01)

def PlayPattern(x, speed):
    buzzer.freq = tones[x]
    leds[x].on()
    buzzer.on()
    sleep(speed)
    leds[x].off()
    buzzer.off()
    sleep(speed)

def GameOver():

    for i in colours:
        PlayPattern(i, 0.1)

    for i in reversed(colours):
        PlayPattern(i, 0.1)

    print("---------------         ",len(pattern),"         ---------------")
    print("----------          GAME OVER          ----------")



# Simon Pattern
pattern = []


# MAIN GAME LOOP

while game_over == False:
    if len(pattern)%2 == 0:
        speed -=0.05
    # Player input pattern
    player_input = []

    # Choose a random colour
    pattern.append(random.choice(colours))

    # play the pattern back to player
    for i in pattern:
        PlayPattern(i, speed)

    while len(player_input) < len(pattern) and game_over == False:
        player_input.append(CheckInput())
        for i in range(len(player_input)):
            if player_input[i] != pattern[i]:
                game_over = True

    sleep(0.5)
                

    # wait for player input



GameOver()

