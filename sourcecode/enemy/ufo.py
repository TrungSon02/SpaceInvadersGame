import random
from sourcecode.enemy.base_boss import BaseBoss, INITIAL_ENEMY_POSITION
from sourcecode.trajectory.basic_bullet import BasicEnemyBullet


class UFO(BaseBoss):
    def __init__(self):
        super().__init__("../image/big_UFO.gif", health=60, bonus_points=20)
        self.start = True
        self.BULLET_INTERVAL = 50
        self.set_up_bullets()

    def set_up_bullets(self):
        for i in range(0, 20):
            bullet = BasicEnemyBullet()
            self.bullets.append(bullet)

    def spawn(self):
        if self.ycor() == INITIAL_ENEMY_POSITION:
            self.goto(0, 450)
            return False
        elif not (235 <= self.ycor() <= 236):
            self.forward(0.2)
            return False
        self.attackable = True
        return True

    def move(self, player_xcor, player_ycor):
        if self.start:
            self.start = False
            self.setheading(0)
        if self.xcor() < -220:
            self.setheading(0)
        elif self.xcor() > 220:
            self.setheading(180)
        self.forward(0.4)

    def get_a_bullet_to_ready(self, ready_xcor, ready_ycor):
        if self.timer % 30 == 0:
            super().get_a_bullet_to_ready(random.randint(round(self.xcor()) - 65, round(self.xcor()) + 65), 159)

    def check_direct_collision(self, player_xcor, player_ycor):
        if self.distance((player_xcor, player_ycor)) < 110:
            return True
        return False

    def process_player_bullet(self, player_bullet_xcor, player_bullet_ycor):
        self.reset_boss_shape("../image/big_UFO.gif")
        if not self.attackable:
            return 0

        # Check Bullet hitting Boss
        if abs(self.distance((player_bullet_xcor, player_bullet_ycor))) < 130:
            return self.damage("../image/big_UFO_damaged.gif")
        return 0
