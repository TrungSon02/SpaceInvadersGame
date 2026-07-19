from turtle import Turtle
import numpy
import random

INITIAL_BULLET_POSITION = -1500

class BaseBullet(Turtle):
    def __init__(self, speed):
        super().__init__()
        self.penup()
        self.speed = speed
        self.reset_bullet()

    def move(self):
        self.forward(self.speed)

    def reset_bullet(self):
        self.goto(INITIAL_BULLET_POSITION, INITIAL_BULLET_POSITION)

    def check_bullet_collision(self, player_xcor, player_ycor):
        return False


class BasicPlayerBullet(BaseBullet):
    def __init__(self):
        super().__init__(speed=1)
        self.shape("square")
        self.color("white")
        self.shapesize(stretch_wid=0.15, stretch_len=0.4)
        self.setheading(90)


class BasicEnemyBullet(BaseBullet):
    def __init__(self):
        super().__init__(speed=1)
        self.shape("square")
        self.color('red')
        self.shapesize(stretch_wid=0.15, stretch_len=0.4)
        self.setheading(-90)

    def check_bullet_collision(self, player_xcor, player_ycor):
        if abs(self.distance((player_xcor, player_ycor))) <= 22:
            return True
        elif 22 < abs(self.distance((player_xcor, player_ycor))) <= 33:
            if -15 < self.ycor() - player_ycor <= 0:
                return True
        return False


class Alien(BaseBullet):
    ALIEN_POSITION = [(-221, 156), (-186, 160), (-160, 179), (-139, 174), (-82, 172), (221, 156), (186, 160),
                      (160, 179), (139, 174), (82, 172)]
    def __init__(self):
        super().__init__(speed=2.5)
        self.shape("../image/alien.gif")
        self.setheading(-90)

    def check_bullet_collision(self, player_xcor, player_ycor):
        if abs(self.distance((player_xcor, player_ycor))) <= 27:
            return True
        elif 27 < abs(self.distance((player_xcor, player_ycor))) < 40 and abs(
                self.ycor() - player_ycor) <= 10:
            return True
        return False

    def reset_bullet(self):
        super().reset_bullet()
        self.setheading(-90)

class Fire(BaseBullet):
    def __init__(self):
        super().__init__(speed=3)
        self.shape("../image/fire.gif")
        self.setheading(-90)

    def launch(self, x, y):
        if self.ycor() == INITIAL_BULLET_POSITION:
            self.goto(x, y - 310)
        else:
            self.forward(3)

    def check_finish_firing(self):
        if self.ycor() < -300:
            return True
        return False

    def check_bullet_collision(self, player_xcor, player_ycor):
        if abs(player_ycor - self.ycor()) <= 18 and abs(self.distance((player_xcor, player_ycor))) <= 73:
            return True
        elif abs(self.distance((player_xcor, player_ycor))) <= 65:
            return True
        return False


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
        self.speed = random.uniform(2,3)
