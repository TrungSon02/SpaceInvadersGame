from sourcecode.trajectory.base_bullet import BaseBullet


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
