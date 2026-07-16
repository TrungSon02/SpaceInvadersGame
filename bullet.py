from turtle import Turtle

INITIAL_BULLET_POSITION = -1500


class BasicBullet(Turtle):
    def __init__(self, **kwargs):
        super().__init__()
        self.shape("square")
        self.color("white")
        self.shapesize(stretch_wid=0.15, stretch_len=0.4)
        self.penup()
        self.setheading(90)
        self.goto(INITIAL_BULLET_POSITION, INITIAL_BULLET_POSITION)

        if kwargs.get("type") == 'enemy':
            self.color('red')
            self.setheading(-90)

    def move(self):
        self.forward(1)

    def reset_bullet(self):
        self.goto(INITIAL_BULLET_POSITION, INITIAL_BULLET_POSITION)