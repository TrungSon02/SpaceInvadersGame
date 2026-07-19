from turtle import Turtle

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
