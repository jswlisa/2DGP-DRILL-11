from pico2d import *

from boy import Boy
from grass import Grass
from bird import Bird
import game_world

import game_framework
import random

boy, bird = None, None

def handle_events():
    global running

    event_list = get_events()
    for event in event_list:
        if event.type == SDL_QUIT:
            game_framework.quit()
        elif event.type == SDL_KEYDOWN and event.key == SDLK_ESCAPE:
            game_framework.quit()
        else:
            boy.handle_event(event)


def init():
    global boy
    global running
    global birds

    running = True
    grass = Grass()
    game_world.add_object(grass, 0)

    boy = Boy()
    game_world.add_object(boy, 1)

    birds = [Bird() for _ in range(10)]

    for bird in birds:
        bird.x = random.randint(0, 1600)
        bird.y = random.randint(300, 600)

    game_world.add_objects(birds, 1)


def update():
    game_world.update()

def draw():
    clear_canvas()
    game_world.render()
    update_canvas()

def finish():
    game_world.clear()

def pause(): pass
def resume(): pass

