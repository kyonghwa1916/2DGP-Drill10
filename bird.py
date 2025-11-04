from pico2d import *
import game_world
import game_framework

PIXEL_PER_METER = (1.0 / 0.01)  # 1pixel = 1cm, 1m = 33.33 pixel => 새의 크기 : 가로 10CM, 세로 8CM
GRAVITY = 9.8  # 중력 가속도 (m/s²)

class Bird:

    def __init__(self, x = 400, y = 300,  throwin_speed = 15, throwin_angle = 45):

        if Bird.image == None:
            Bird.image = load_image('bird_animation.png')
        self.x, self.y = x, y

    def draw(self):
        self.image.draw(self.x, self.y)

    def update(self):
        # 위치 업데이트
        self.x += self.xv * game_framework.frame_time * PIXEL_PER_METER
        # 지면 충돌 처리
        if self.y < 60:
            game_world.remove_object(self)
