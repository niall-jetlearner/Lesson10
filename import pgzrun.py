import pgzrun
from random import randint

WIDTH = 600
HEIGHT = 500

score = 0
game_over = False

bee = Actor("ash")
bee.pos = (100,100)

flower = Actor("Pikachu")
flower.pos = (200,200)

def draw():
    screen.blit("background", (0,0))
    pikachu.draw()
    ash.draw()
    screen.draw.text("Score: " + str(score), colour = "black", topleft = (10,10))

    if game_over:
        screen.fill("pink")
        screen.draw.text("Time's Up! Your Final Score is " + str(score), midtop = (WIDTH/2,10), fontsize=40, colour = "red")


def fplace():
    pikachu.x = randint(50, WIDTH - 50)
    pikachu.y = randint(50, HEIGHT - 50)


def time_up():
    global game_over
    game_over = True


def update():
    global score

    if keyboard.left:
        ash.x = ash.x - 2

    if keyboard.right:
        ash.x = ash.x + 2

    if keyboard.up:
        ash.y = ash.y - 2

    if keyboard.down:
        ash.y = ash.y + 2

    pikachu_collected = ash.colliderect(pikachu)

    if flower_collected:
        score = score + 10
        place_pikachu()

clock.schedule(time_up, 60.00)

pgzrun.go()