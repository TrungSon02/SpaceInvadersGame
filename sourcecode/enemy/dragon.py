import numpy
import random
from sourcecode.enemy.base_enemy import INITIAL_ENEMY_POSITION
from sourcecode.enemy.base_boss import BaseBoss
from sourcecode.trajectory.base_bullet import INITIAL_BULLET_POSITION
from sourcecode.trajectory.asteroid import Asteroid
from sourcecode.trajectory.fire import Fire


class Dragon(BaseBoss):
    def __init__(self):
        super().__init__(image_url="../image/dragon.gif", health=80, bonus_points=60)
        self.fire = None
        self.alpha = None
        self.state = "spawn"  # fluctuate_up, fluctuate_down, retreat, launch, spawn, shoot
        self.first_encounter = True
        self.set_up_bullet()

    def set_up_bullet(self):
        for i in range(0, 7):
            asteroid = Asteroid()
            self.bullets.append(asteroid)

        self.fire = Fire()

    def spawn(self):
        if self.ycor() == INITIAL_ENEMY_POSITION:
            self.goto(0, 650)
            return False
        elif not (270 <= self.ycor() <= 271):
            if self.first_encounter:
                self.forward(0.2)
            else:
                self.forward(1)
            return False
        self.state = "fluctuate_up"
        self.first_encounter = False
        self.attackable = True
        return True

    def move(self, player_xcor, player_ycor):
        if self.timer % 2500 == 0 and self.timer != 0:
            self.state = "launch"

        if self.state == "retreat":
            self.retreat()
        elif self.state == "launch":
            self.launch(player_xcor)
        elif self.state == "spawn":
            self.attackable = False
            self.spawn()
        elif self.state == "fluctuate_down":
            self.setheading(-90)
            self.forward(0.1)
            if self.timer % 100 == 0:
                self.state = "fluctuate_up"
        elif self.state == "fluctuate_up":
            self.setheading(90)
            self.forward(0.1)
            if self.timer % 100 == 0:
                self.state = "fluctuate_down"

    def retreat(self):
        self.setheading(90)
        if self.ycor() < 650:
            self.forward(5)
        else:
            self.goto(INITIAL_ENEMY_POSITION, INITIAL_ENEMY_POSITION)
            self.setheading(-90)
            self.state = "spawn"

    def get_alpha(self, player_x):
        try:
            self.alpha = numpy.arctan(abs(600-self.ycor()) / abs(player_x-self.xcor())) * 180 / 3.14
        except ZeroDivisionError:
            self.alpha = 90
        if self.xcor() > player_x:
            self.alpha = 180 - self.alpha
        self.setheading(self.alpha)

    def launch(self, player_xcor):
        if self.alpha is None:
            self.get_alpha(player_xcor)

        if self.ycor() < 600 and self.heading() != 270:
            self.forward(1)
        else:
            self.setheading(-90)
            if 290 <= self.ycor():
                self.forward(10)
            else:
                self.alpha = None
                self.state = "shoot"

    def shoot_at_player(self, player_xcor, player_ycor):
        self.timer += 1
        if not self.attackable:
            return
        if self.state == "fluctuate_up" or self.state == "fluctuate_down":
            if self.timer % 50 == 0:
                for asteroid in self.bullets:
                    if asteroid.ycor() == INITIAL_BULLET_POSITION:
                        asteroid.goto(random.choice(asteroid.POSITION_LIST))
                        asteroid.get_and_set_alpha(player_xcor, player_ycor)
                        break

            self.move_bullets()
            self.reset_bullets()

        elif self.state == "launch":
            for asteroid in self.bullets:
                asteroid.reset_bullet()

        elif self.state == "shoot":
            self.fire.launch(self.xcor(), self.ycor())
            if self.fire.check_finish_firing():
                self.fire.reset_bullet()
                self.state = "retreat"

    def check_direct_collision(self, player_xcor, player_ycor):
        if player_ycor - self.ycor() > -97 and abs(player_xcor - self.xcor()) <= 285:
            return True
        elif -347 < player_ycor - self.ycor() < -319 and abs(player_xcor - self.xcor()) <= 30:
            return True
        elif -319 < player_ycor - self.ycor() < -303 and abs(player_xcor - self.xcor()) <= 45:
            return True
        elif -303 < player_ycor - self.ycor() < -267 and abs(player_xcor - self.xcor()) <= 50:
            return True
        elif -267 < player_ycor - self.ycor() < -234 and abs(player_xcor - self.xcor()) <= 64:
            return True
        elif -234 < player_ycor - self.ycor() < -97 and abs(player_xcor - self.xcor()) <= 80:
            return True
        return False

    def process_player_bullet(self, player_bullet_xcor, player_bullet_ycor):
        self.reset_boss_shape("../image/dragon.gif")
        if not self.attackable:
            return 0

        # Check My Bullet Hitting the Dragon
        if ((player_bullet_ycor - self.ycor() > -85 and abs(player_bullet_xcor - self.xcor()) <= 273) or
                (-335 < player_bullet_ycor - self.ycor() < -85 and abs(player_bullet_xcor - self.xcor()) <= 39)):
            return self.damage("../image/dragon_damaged.gif")

        # Check My Bullet hitting the Asteroid
        for asteroid in self.bullets:
            if abs(asteroid.distance((player_bullet_xcor, player_bullet_ycor))) <= 65:
                asteroid.reset_bullet()
                return -1
        return 0
