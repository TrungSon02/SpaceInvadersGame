from sourcecode.trajectory.base_bullet import BaseBullet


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
