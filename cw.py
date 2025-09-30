import pgzrun
import random

FONT_OPTION = (255,255,255)
WIDTH = 800
HEIGHT = 600
CENTER_X =  WIDTH/2
CENTER_Y =  HEIGHT/2
CENTER = (CENTER_X, CENTER_Y)
FINAL_LEVEL = 6
START_SPEED = 10
ITEMS = ["bag", "battery", "bottle", "crisps"]

game_over = False
game_complete = False
current_level = 1
# bag = Actor (paper)
items = []
animations = []

def draw():
    global items, current_level, game_over, game_complete
    screen.clear()
    screen.blit("bg", (0,0))
    if game_over:
        display_message("GAME OVER!, try again!")
    elif game_complete:
        display_message("WELL DONE!, you won!")
    else :
        for item in items:
            item.draw()

def update():
    global items
    if len (items) == 0:
        items = make_items(current_level)
    
def make_items():
    items_to_create = get_option_to_create(number_of_extra_items)
    new_items = create_items(items_to_create)
    

