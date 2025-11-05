# Import the Pygame Zero Library
import pgzrun
from random import randint

# Pygame Standard for deciding the title of your game window
TITLE = "Good Shot"
# Pygame Standard for deciding the width and height for your game window in pixels
WIDTH = 500
HEIGHT = 500

# variable to store the msg displayed on your screen


# Actor is built-in object in pgzero
# interacts with other actors, move around on screen
# Similar to Sprite in Scratch


alien = Actor("alien")
msg = ""


# Default function which will be called to update the screen
def draw():
    # screen is another built-in object
    screen.clear()
    screen.fill(color=("#F22B29"))
    #  place_alien()
    alien.draw()
    screen.draw.text(msg, center=(400, 20), fontsize=30, color="black")


def update():
    pass


def place_alien():
    alien.x = randint(50, 450)
    alien.y = randint(50, 450)


def on_mouse_down(pos):
    # print("Hello World")
    global msg
    if alien.collidepoint(pos):
        msg = "Good Shot"
        place_alien()
    else:
        msg = "You missed"


# This method needs to be called to start processing
place_alien()
pgzrun.go()
