from turtle import Screen, Turtle
from sourcecode.trajectory.bullet import BasicPlayerBullet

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
        self.shape("../image/spaceship.gif")
        self.penup()
        self.setheading(0)
        self.bullets = []
        self.set_up_bullets()
        self.SHOOT_INTERVAL = 60
        self.timer = 0

        self.goto(0, PLAYER_POSITION)

    def goto_handler(self, x, y):
        onmove(self.screen, None)  # avoid overlapping events
        self.goto(x, y)
        onmove(self.screen, self.goto_handler)

    def move(self):
        onmove(self.screen, self.goto_handler)

    def set_up_bullets(self):
        for i in range(0, 15):
            bullet = BasicPlayerBullet()
            self.bullets.append(bullet)

    def shoot(self):
        self.timer += 1
        if self.timer % self.SHOOT_INTERVAL == 0:
            for bullet in self.bullets:
                if bullet.ycor() == INITIAL_BULLET_POSITION:
                    bullet.goto(self.xcor(), self.ycor())
                    break

        for bullet in self.bullets:
            if bullet.ycor() != INITIAL_BULLET_POSITION:
                bullet.move()

        for bullet in self.bullets:
            if abs(bullet.ycor()) > 300:
                bullet.reset_bullet()