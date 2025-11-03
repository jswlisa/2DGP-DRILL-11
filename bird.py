from pico2d import load_image, get_time
from state_machine import StateMachine

class Bird:
    def __init__(self):
        self.image = load_image('bird_animation.png')
        self.state_machine = StateMachine()

    def draw(self):
        self.state_machine.draw()