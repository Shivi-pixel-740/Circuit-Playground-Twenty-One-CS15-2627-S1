import random
import time
from adafruit_circuitplayground.express import cpx

#  brightness
cpx.pixels.brightness = 0.3

# Game variables
player_total = 0
dealer_total = 0
score = 0
player_turn = True

while True:

    if cpx.button_a and player_turn:
        number = random.randint(1, 10)
        player_total += number

        cpx.pixels.fill((255, 0, 0))

        print("You drew:", number)
        print("Your total:", player_total)
        if player_total == 21:
            print("You got 21! You win!")
            cpx.pixels.fill((0, 255, 0))
            score += 2
            player_turn = False

        elif player_total > 21:
            print("Bust! You lose!")
            cpx.pixels.fill((255, 80, 0))
            player_turn = False


        while cpx.button_a:
            pass

        if not player_turn:
            print("Your score:", score)
            player_total = 0
            dealer_total = 0
            player_turn = True


    if cpx.button_b and player_turn:
        cpx.pixels.fill((0, 0, 255))
        time.sleep(4)
        print("You chose to stay!")
        player_turn = False
        dealer_total = 0

        while dealer_total < 17:
            number = random.randint(1, 10)
            dealer_total += number
            print("Dealer drew:", number)
            print("Dealer total:", dealer_total)

            if dealer_total > 21:
                print("Dealer busts! You win!")
                cpx.pixels.fill((0, 255, 0))
                score += 1
                break

        if dealer_total <= 21:
            if player_total > dealer_total:
                    print("You win!")
                    cpx.pixels.fill((0, 255, 0))
                    score += 1

            elif player_total < dealer_total:
                    print("Dealer wins!")
                    cpx.pixels.fill((255, 0, 0))

            else:
                    print("It's a tie!")
                    cpx.pixels.fill((255, 255, 0))

        while cpx.button_b:
            pass

        print("Your score:", score)

        player_total = 0
        dealer_total = 0
        player_turn = True