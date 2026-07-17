from turtle import Turtle

INITIAL_BULLET_POSITION = -1500

class BaseBullet(Turtle):
    def __init__(self, speed):
        super().__init__()
        self.speed = speed

    def move(self):
        self.forward(self.speed)

    def reset_bullet(self):
        self.goto(INITIAL_BULLET_POSITION, INITIAL_BULLET_POSITION)

class BasicBullet(BaseBullet):
    def __init__(self, **kwargs):
        super().__init__(speed=1)
        self.shape("square")
        self.color("white")
        self.shapesize(stretch_wid=0.15, stretch_len=0.4)
        self.penup()
        self.setheading(90)
        self.reset_bullet()

        if kwargs.get("type") == 'enemy':
            self.color('red')
            self.setheading(-90)


class Alien(BaseBullet):
    def __init__(self):
        super().__init__(speed=2.5)
        self.shape("image/alien.gif")
        self.penup()
        self.setheading(-90)
        self.ALIEN_POSITION = [(-221, 156), (-186, 160), (-160, 179), (-139, 174), (-82, 172), (221, 156), (186, 160),
                          (160, 179), (139, 174), (82, 172)]
        self.goto(INITIAL_BULLET_POSITION, INITIAL_BULLET_POSITION)

