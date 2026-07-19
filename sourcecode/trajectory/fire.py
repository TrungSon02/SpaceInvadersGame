from sourcecode.trajectory.base_bullet import BaseBullet, INITIAL_BULLET_POSITION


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
