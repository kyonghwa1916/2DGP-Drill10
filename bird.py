import random

from pico2d import *
import game_world
import game_framework

PIXEL_PER_METER = (1.0 / 0.01)  # 1pixel = 1cm, 1m = 33.33 pixel => 새의 크기 : 가로 10CM, 세로 8CM
GRAVITY = 9.8  # 중력 가속도 (m/s²)

TIME_PER_ACTION = 1
ACTION_PER_TIME = 1.0 / TIME_PER_ACTION
FRAMES_PER_ACTION = 10

class Bird:

    def __init__(self, x = 800, y = 300, frame_x = 0, frame_y = 0):

        self.image = load_image('bird_animation.png')
        self.x, self.y = x, y
        self.frame_x = random.randint(0, 4)
        self.frame_y = random.randint(0, 2)
        self.face_dir = 1

    def draw(self):
        if self.face_dir == 1: # right
            self.image.clip_draw(int(self.frame_x) * 182, int(self.frame_y) * 167, 182, 167, self.x, self.y, 100, 100)
        else:
            self.image.clip_composite_draw(int(self.frame_x) * 182, int(self.frame_y) * 167, 182, 167, 0, 'h', self.x, self.y, 100, 100)
    def update(self):
        self.frame_x = (self.frame_x + FRAMES_PER_ACTION * ACTION_PER_TIME * game_framework.frame_time)
        if self.frame_y == 0:  # 마지막 줄 (프레임 4개짜리)
            if self.frame_x >= 4:
                self.frame_x = 0
                self.frame_y -= 1
                if self.frame_y < 0:
                    self.frame_y = 2  # 맨 위 줄로 돌아감
        else:  # 나머지 줄 (프레임 5개짜리)
            if self.frame_x >= 5:
                self.frame_x = 0
                self.frame_y -= 1
                if self.frame_y < 0:
                    self.frame_y = 2
                # 위치 업데이트
        if self.x >= 1550 or self.x <= 50: # 프레임크기 : 1600*900
            self.face_dir *= -1
        self.x += self.face_dir * game_framework.frame_time * PIXEL_PER_METER