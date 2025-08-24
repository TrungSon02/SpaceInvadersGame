from turtle import Screen, Turtle

PLAYER_POSITION = -250
INITIAL_BULLET_POSITION = -1500

def onmove(self, fun, add=None):
    if fun is None:
        self.cv.unbind('<Motion>')
    else:
        def eventfun(event):
            fun(self.cv.canvasx(event.x) / self.xscale, -self.cv.canvasy(event.y) / self.yscale)
        self.cv.bind('<Motion>', eventfun, add)

class Player(Turtle):
    def __init__(self, screen: Screen):
        super().__init__()
        self.screen = screen
        self.shape("image/spaceship.gif")
        self.penup()
        self.setheading(0)

        self.goto(0, PLAYER_POSITION)

    def goto_handler(self, x, y):
        onmove(self.screen, None)  # avoid overlapping events
        self.goto(x, y)
        onmove(self.screen, self.goto_handler)

    def move(self):
        onmove(self.screen, self.goto_handler)



class Bullet(Turtle):
    def __init__(self, **kwargs):
        super().__init__()
        self.shape("square")
        self.color("white")
        self.shapesize(stretch_wid=0.15, stretch_len=0.4)
        self.penup()
        self.setheading(90)
        self.goto(INITIAL_BULLET_POSITION, INITIAL_BULLET_POSITION)

        if kwargs.get("type") == 'enemy1':
            self.color('red')
            self.setheading(-90)

    def move(self):
        self.forward(1)


