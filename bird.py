from pico2d import *
import game_world
import game_framework

PIXEL_PER_METER = (1.0 / 0.01)  # 1pixel = 1cm, 1m = 33.33 pixel => 새의 크기 : 가로 10CM, 세로 8CM
GRAVITY = 9.8  # 중력 가속도 (m/s²)

TIME_PER_ACTION = 1
ACTION_PER_TIME = 1.0 / TIME_PER_ACTION
FRAMES_PER_ACTION = 10

class Bird:

    def __init__(self, x = 800, y = 300):

        self.image = load_image('bird_animation.png')
        self.x, self.y = x, y
        self.frame = 0
        self.face_dir = 1
        self.dir = 0

    def draw(self):
        if self.face_dir == 1: # right
            self.image.clip_draw(int(self.frame) * 182, 0, 182, 167, self.x, self.y, 100, 100)
        else:
            self.image.clip_composite_draw(int(self.frame) * 182, 0, 182, 167, 0, 'h', self.x, self.y, 100, 100)
    def update(self):
        self.frame = (self.frame + FRAMES_PER_ACTION * ACTION_PER_TIME * game_framework.frame_time) % 5
        # 위치 업데이트
        if self.x >= 1550 or self.x <= 50: # 프레임크기 : 1600*900
            self.face_dir *= -1
        self.x += self.face_dir * game_framework.frame_time * PIXEL_PER_METER
        # 지면 충돌 처리
        if self.y < 60:
            game_world.remove_object(self)