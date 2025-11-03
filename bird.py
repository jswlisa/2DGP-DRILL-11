from pico2d import load_image, get_time
from state_machine import StateMachine
import game_framework

#Bird Action Speed
TIME_PER_ACTION = 0.8
ACTION_PER_TIME = 1.0 / TIME_PER_ACTION
FRAMES_PER_ACTION = 8

# Bird Fly Speed
PIXEL_PER_METER = (10.0 / 0.3)
FLY_SPEED_KMPH = 40.0
FLY_SPEED_MPM = (FLY_SPEED_KMPH * 1000.0 / 60.0)
FLY_SPEED_MPS = (FLY_SPEED_MPM / 60.0)
FLY_SPEED_PPS = (FLY_SPEED_MPS * PIXEL_PER_METER)

class Fly:
    def __init__(self, bird):
        self.bird = bird

    def enter(self, e):
        self.bird.wait_time = get_time()
        self.bird.dir = 1
        self.bird.row = 2

    def do(self):
        self.bird.frame = (self.bird.frame + FRAMES_PER_ACTION * ACTION_PER_TIME * game_framework.frame_time) % 14
        self.bird.x += self.bird.dir * FLY_SPEED_PPS * game_framework.frame_time

        if self.bird.frame >= 5:
            self.bird.row -= 1
            self.bird.frame = 0
        elif self.bird.frame >= 4 and self.bird.row <= 0:
            self.bird.frame = 0
            self.bird.row = 2

        if self.bird.x >= 1600:
            self.bird.dir = self.bird.face_dir = -1
        elif self.bird.x <= 0:
            self.bird.dir = self.bird.face_dir = 1

    def draw(self):
        if self.bird.face_dir == 1:
            self.bird.image.clip_draw(int(self.bird.frame) * 182, 168 * self.bird.row, 182, 168, self.bird.x, self.bird.y, 100, 100)
        else:
            self.bird.image.clip_composite_draw(int(self.bird.frame) * 182, 168 * self.bird.row, 182, 168, 0, 'h', self.bird.x, self.bird.y, 100, 100)



class Bird:
    def __init__(self):
        self.x, self.y = 300, 500
        self.frame = 0
        self.face_dir = 1
        self.dir = 0
        self.image = load_image('bird_animation.png')

        self.fly = Fly(self)
        self.state_machine = StateMachine(
            self.fly, {}
        )

    def update(self):
        self.state_machine.update()

    def draw(self):
        self.state_machine.draw()