from pico2d import load_image, get_time
from state_machine import StateMachine

class Fly:
    def __init__(self, bird):
        self.bird = bird

    def do(self):
        pass

    def draw(self):
        pass


class Bird:
    def __init__(self):
        self.image = load_image('bird_animation.png')
        self.fly = Fly(self)
        self.state_machine = StateMachine(
            self.fly, {}
        )

    def draw(self):
        self.state_machine.draw()