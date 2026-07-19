import random
import numpy
from sourcecode.enemy.base_enemy import BaseEnemy, INITIAL_ENEMY_POSITION
from sourcecode.trajectory.basic_bullet import BasicEnemyBullet


class BasicEnemy(BaseEnemy):
    def __init__(self):
        super().__init__("../image/enemy_1.gif")
        self.set_up_bullet()
        self.health = 1
        self.BULLET_INTERVAL = random.randint(90, 110)
        self.can_shoot = True

    def set_up_bullet(self):
        for i in range(0, 3):
            bullet = BasicEnemyBullet()
            self.bullets.append(bullet)

    def spawn(self):
        self.goto(random.randint(-250, 250), random.randint(300, 1500))

    def move(self, player_xcor, player_ycor):
        self.forward(0.5)
        if self.ycor() < 250:
            if player_xcor >= self.xcor() and player_ycor >= self.ycor():
                alpha = numpy.arcsin((abs(self.ycor() - player_ycor)) / abs(self.distance((player_xcor, player_ycor)))) * 180 / 3.14
                self.setheading(alpha)
            elif player_xcor < self.xcor() and player_ycor >= self.ycor():
                alpha = numpy.arcsin((abs(self.ycor() - player_ycor)) / abs(self.distance((player_xcor, player_ycor)))) * 180 / 3.14
                self.setheading(180 - alpha)
            elif player_xcor < self.xcor() and player_ycor < self.ycor():
                alpha = numpy.arcsin((abs(self.xcor() - player_xcor)) / abs(self.distance((player_xcor, player_ycor)))) * 180 / 3.14
                self.setheading(-alpha - 90)
            else:
                alpha = numpy.arcsin((abs(self.xcor() - player_xcor)) / abs(self.distance((player_xcor, player_ycor)))) * 180 / 3.14
                self.setheading(-90 + alpha)

    def get_a_bullet_to_ready(self, player_xcor, player_ycor):
        if (round(self.ycor()) % self.BULLET_INTERVAL == 0 and self.ycor() < 300) and abs(self.xcor()) <= 285:
            if self.can_shoot:
                super().get_a_bullet_to_ready(self.xcor() + random.uniform(-15, 15), self.ycor())
                self.can_shoot = False
        else:
            self.can_shoot = True

    def shoot(self):
        self.move_bullets()
        self.reset_bullets()

    def die(self):
        for bullet in self.bullets:
            bullet.reset_bullet()
        self.goto(INITIAL_ENEMY_POSITION, INITIAL_ENEMY_POSITION)

    def check_direct_collision(self, player_xcor, player_ycor):
        if abs(self.distance((player_xcor, player_ycor))) < 50:
            return True
        return False

    def process_player_bullet(self, player_bullet_xcor, player_bullet_ycor):
        if abs(self.distance((player_bullet_xcor, player_bullet_ycor))) < 40:
            self.spawn()
            return self.health
        return 0
