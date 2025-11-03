from pico2d import load_image, get_time
from state_machine import StateMachine

class Bird:
    def __init__(self):
        self.image = load_image('bird_animation.png')

    def update(self):
        pass

    def draw(self):
        pass

    def handle_events(self):
        pass