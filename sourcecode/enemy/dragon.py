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
        self.first_encounter = True
        self.phases = []
        self.current_phase = 0
        self.set_up_bullet()
        self.set_up_phase()

    def set_up_bullet(self):
        for i in range(0, 7):
            asteroid = Asteroid()
            self.bullets.append(asteroid)

        self.fire = Fire()

    def set_up_phase(self):
        self.phases.append(NormalPhase(self))
        self.phases.append(FirePhase(self))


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

    def change_phase(self):
        self.phases[self.current_phase].reset_phase()
        self.current_phase = (self.current_phase + 1) % len(self.phases)

    def move(self, player_xcor, player_ycor):
        self.phases[self.current_phase].move(player_xcor, player_ycor)

    def shoot_at_player(self, player_xcor, player_ycor):
        self.timer += 1
        if not self.attackable:
            return
        self.phases[self.current_phase].shoot(player_xcor, player_ycor)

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

    def is_phase_completed(self):
        return self.phases[self.current_phase].is_complete()


class BaseDragonPhase:
    def __init__(self, dragon):
        self.dragon = dragon

    def move(self, player_xcor, player_ycor):
        raise NotImplementedError

    def shoot(self, player_xcor, player_ycor):
        raise NotImplementedError

    def reset_phase(self):
        raise NotImplementedError

    def is_complete(self):
        raise NotImplementedError

class NormalPhase(BaseDragonPhase):
    def __init__(self, dragon):
        super().__init__(dragon)
        self.state = "up"
        self.shoot_timer = 0
        self.fluctuate_timer = 0

    def move(self, player_xcor, player_ycor):
        self.fluctuate_timer += 1
        if self.state == "down":
            self.dragon.setheading(-90)
            self.dragon.forward(0.1)
        elif self.state == "up":
            self.dragon.setheading(90)
            self.dragon.forward(0.1)

        if self.fluctuate_timer % 100 == 0:
            if self.state == "up":
                self.state = "down"
            elif self.state == "down":
                self.state = "up"

    def shoot(self, player_xcor, player_ycor):
        self.shoot_timer += 1
        if self.shoot_timer % 50 == 0:
            for asteroid in self.dragon.bullets:
                if asteroid.ycor() == INITIAL_BULLET_POSITION:
                    asteroid.goto(random.choice(asteroid.POSITION_LIST))
                    asteroid.get_and_set_alpha(player_xcor, player_ycor)
                    break

        self.dragon.move_bullets()
        self.dragon.reset_bullets()

    def is_complete(self):
        if self.fluctuate_timer % 2500 == 0 and self.fluctuate_timer != 0:
            return True
        return False


    def reset_phase(self):
        self.state = "up"
        self.fluctuate_timer = 0
        self.shoot_timer
        for asteroid in self.dragon.bullets:
            asteroid.reset_bullet()



class FirePhase(BaseDragonPhase):
    def __init__(self, dragon):
        super().__init__(dragon)
        self.state = "launch"
        self.alpha = None
        self.complete = False

    def move(self, player_xcor, player_ycor):
        if self.state == "retreat":
            self.retreat()
        elif self.state == "launch":
            self.launch(player_xcor)
        elif self.state == "spawn":
            self.dragon.attackable = False
            if self.dragon.spawn():
                self.complete = True

    def shoot(self, player_xcor, player_ycor):
        if self.state == "shoot":
            self.dragon.fire.launch(self.dragon.xcor(), self.dragon.ycor())
            if self.dragon.fire.check_finish_firing():
                self.dragon.fire.reset_bullet()
                self.state = "retreat"

    def retreat(self):
        self.dragon.setheading(90)
        if self.dragon.ycor() < 650:
            self.dragon.forward(5)
        else:
            self.dragon.goto(INITIAL_ENEMY_POSITION, INITIAL_ENEMY_POSITION)
            self.dragon.setheading(-90)
            self.state = "spawn"


    def get_alpha(self, player_x):
        try:
            self.alpha = numpy.arctan(abs(600-self.dragon.ycor()) / abs(player_x-self.dragon.xcor())) * 180 / 3.14
        except ZeroDivisionError:
            self.alpha = 90
        if self.dragon.xcor() > player_x:
            self.alpha = 180 - self.alpha
        self.dragon.setheading(self.alpha)

    def launch(self, player_xcor):
        if self.alpha is None:
            self.get_alpha(player_xcor)

        if self.dragon.ycor() < 600 and self.dragon.heading() != 270:
            self.dragon.forward(1)
        else:
            self.dragon.setheading(-90)
            if 290 <= self.dragon.ycor():
                self.dragon.forward(10)
            else:
                self.alpha = None
                self.state = "shoot"

    def reset_phase(self):
        self.state = "launch"
        self.alpha = None
        self.complete = False

    def is_complete(self):
        return self.complete
