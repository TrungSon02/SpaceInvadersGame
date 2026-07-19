import random
from sourcecode.enemy.base_enemy import INITIAL_ENEMY_POSITION
from sourcecode.enemy.base_boss import BaseBoss
from sourcecode.trajectory.base_bullet import INITIAL_BULLET_POSITION
from sourcecode.trajectory.alien import Alien


class Plane(BaseBoss):
    def __init__(self):
        super().__init__("../image/plane.gif", health=55, bonus_points=40)
        self.set_up_bullet()

    def set_up_bullet(self):
        for i in range(0, 20):
            alien = Alien()
            self.bullets.append(alien)

    def spawn(self):
        if self.ycor() == INITIAL_ENEMY_POSITION:
            self.goto(0, 450)
            return False
        elif not (235 <= self.ycor() <= 236):
            self.forward(0.2)
            return False
        self.attackable = True
        return True

    def get_a_bullet_to_ready(self, ready_xcor, ready_ycor):
        if self.timer % 30 == 0:
            for alien in self.bullets:
                if alien.ycor() == INITIAL_BULLET_POSITION:
                    alien.goto(random.choice(alien.ALIEN_POSITION))
                    if alien.xcor() < 0:
                        alien.left(random.randint(0, 70))
                    else:
                        alien.right(random.randint(0, 70))
                    break

    def check_direct_collision(self, player_xcor, player_ycor):
        if player_ycor >= 166:
            return True
        elif player_ycor >= 74 and abs(player_ycor) <= 60:
            return True
        return False

    def process_player_bullet(self, player_bullet_xcor, player_bullet_ycor):
        self.reset_boss_shape("../image/plane.gif")
        if not self.attackable:
            return 0

        if self.distance((player_bullet_xcor, player_bullet_ycor)) < 70:
            return self.damage("../image/plane_damaged.gif")
        return 0
