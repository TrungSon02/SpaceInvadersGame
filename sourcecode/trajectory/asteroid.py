import numpy
import random
from sourcecode.trajectory.base_bullet import BaseBullet


class Asteroid(BaseBullet):
    POSITION_LIST = [(-249, 163), (-121, 185), (106, 180), (217, 156)]

    def __init__(self):
        super().__init__(speed=2.5)
        self.shape("../image/asteroid.gif")
        self.alpha = None

    def get_and_set_alpha(self, x, y):
        try:
            self.alpha = numpy.arctan(abs(y - self.ycor()) / abs(x - self.xcor())) * 180 / 3.14
        except ZeroDivisionError:
            self.alpha = 90

        if self.xcor() < x:
            self.alpha = -self.alpha
        else:
            self.alpha = -(180 - self.alpha)
        self.alpha += random.uniform(-20, 20)
        self.setheading(self.alpha)

    def check_bullet_collision(self, player_xcor, player_ycor):
        if abs(self.distance((player_xcor, player_ycor))) <= 77:
            return True
        return False

    def move(self):
        super().move()
        self.speed = random.uniform(1, 3.5)
