from turtle import Turtle
import numpy
import random
from sourcecode.trajectory.bullet import INITIAL_BULLET_POSITION, Alien, Asteroid, Fire, BasicEnemyBullet

INITIAL_ENEMY_POSITION = 2000


class BaseEnemy(Turtle):
    def __init__(self, image_url):
        super().__init__()
        self.set_up_data(image_url)
        self.bullets = []
        self.spawned = False

    def set_up_data(self, image_url):
        self.shape(image_url)
        self.penup()
        self.setheading(-90)
        self.goto(INITIAL_ENEMY_POSITION, INITIAL_ENEMY_POSITION)

    def reset_bullets(self):
        for bullet in self.bullets:
            if abs(bullet.ycor()) > 300:
                bullet.reset_bullet()

    def check_own_bullet_collision(self, player_xcor, player_ycor):
        for bullet in self.bullets:
            if bullet.check_bullet_collision(player_xcor, player_ycor):
                return True
        return False

    def set_up_bullet(self):
        raise NotImplementedError

    def spawn(self):
        raise NotImplementedError

    def move(self, *args):
        pass

    def shoot(self, *args):
        raise NotImplementedError

    def die(self):
        raise NotImplementedError

    def check_direct_collision(self, player_xcor, player_ycor):
        raise NotImplementedError

    def process_player_bullet(self, player_bullet_xcor, player_bullet_ycor):
        raise NotImplementedError


class BasicEnemy(BaseEnemy):
    def __init__(self):
        super().__init__("../image/enemy_1.gif")
        self.set_up_bullet()
        self.health = 1
        self.BULLET_INTERVAL = random.randint(90,110)
        self.can_shoot = True

    def set_up_bullet(self):
        for i in range(0, 3):
            bullet = BasicEnemyBullet()
            self.bullets.append(bullet)

    def spawn(self):
        self.goto(random.randint(-250, 250), random.randint(300, 1500))

    def move(self, *args):
        self.forward(0.5)
        player_xcor = args[0]
        player_ycor = args[1]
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

    def shoot(self, *args):
        if (round(self.ycor()) % self.BULLET_INTERVAL == 0 and self.ycor() < 300) and abs(self.xcor()) <= 285:
            if self.can_shoot:
                for bullet in self.bullets:
                    if bullet.ycor() == INITIAL_BULLET_POSITION:
                        bullet.goto(self.xcor() + random.uniform(-15, 15), self.ycor())
                        break
                self.can_shoot = False
        else:
            self.can_shoot = True

        for bullet in self.bullets:
            if bullet.ycor() != INITIAL_BULLET_POSITION:
                bullet.move()

        self.reset_bullets()

    def die(self):
        self.spawned = False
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


class BasicWave:
    def __init__(self):
        self.enemies = []
        self.set_up_data()
        self.timer = 0
        self.spawned = False

    def set_up_data(self):
        for i in range(0, 25):
            enemy = BasicEnemy()
            self.enemies.append(enemy)

    def spawn(self):
        self.timer = 0
        for enemy in self.enemies:
            enemy.spawn()
        self.spawned = True


    def move(self, *args):
        for enemy in self.enemies:
            enemy.move(*args)

    def shoot(self, *args):
        for enemy in self.enemies:
            enemy.shoot()

    def check_own_bullet_collision(self, player_xcor, player_ycor):
        for enemy in self.enemies:
            if enemy.check_own_bullet_collision(player_xcor, player_ycor):
                return True
        return False

    def check_direct_collision(self, player_xcor, player_ycor):
        for enemy in self.enemies:
            if enemy.check_direct_collision(player_xcor, player_ycor):
                return True
        return False

    def process_player_bullet(self, player_bullet_xcor, player_bullet_ycor):
        point = 0
        for enemy in self.enemies:
            point += enemy.process_player_bullet(player_bullet_xcor, player_bullet_ycor)
        return point

    def is_alive(self):
        self.timer += 1
        if self.timer > 3000:
            self.reset()
            return False
        return True

    def reset(self):
        for enemy in self.enemies:
            enemy.die()
        self.spawned = False
        self.timer = 0

class BaseBoss(BaseEnemy):
    def __init__(self, image_url, health, bonus_points):
        super().__init__(image_url)
        self.attackable = False
        self.timer = 0
        self.shape_reset_mark = 0
        self.current_health = health
        self.bonus_points = bonus_points

    def damage(self, damage_img_url):
        self.current_health -= 1
        self.shape(damage_img_url)
        self.shape_reset_mark = self.timer
        if self.current_health <= 0:
            self.die()
            return self.bonus_points
        return 1

    def die(self):
        self.goto(INITIAL_ENEMY_POSITION, INITIAL_ENEMY_POSITION)
        self.attackable = False
        for bullet in self.bullets:
            bullet.reset_bullet()

    def is_alive(self):
        if self.current_health <= 0:
            return False
        return True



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
            self.goto(0,450)
            return
        elif not (235 <= self.ycor() <= 236):
            self.forward(0.2)
            return
        self.spawned = True
        self.attackable = True

    def move(self, *args):
        if self.start:
            self.start = False
            self.setheading(0)
        if self.xcor() < -220:
            self.setheading(0)
        elif self.xcor() > 220:
            self.setheading(180)
        self.forward(0.4)

    def shoot(self, *args):
        self.timer += 1
        if not self.attackable:
            return
        if self.timer % 30 == 0:
            for bullet in self.bullets:
                if bullet.ycor() == INITIAL_BULLET_POSITION:
                    bullet.goto(random.randint(round(self.xcor()) - 65, round(self.xcor()) + 65), 159)
                    break

        for bullet in self.bullets:
            if bullet.ycor() != INITIAL_BULLET_POSITION:
                bullet.move()

        self.reset_bullets()

    def check_direct_collision(self, player_xcor, player_ycor):
        if self.distance((player_xcor, player_ycor)) < 110:
            return True
        return False

    def process_player_bullet(self, player_bullet_xcor, player_bullet_ycor):
        if not self.attackable:
            return 0

        # Retrieve Boss Original Shape
        if self.timer > self.shape_reset_mark + 10:
            self.shape("../image/big_UFO.gif")

        # Check Bullet hitting Boss
        if abs(self.distance((player_bullet_xcor, player_bullet_ycor))) < 130:
            return self.damage("../image/big_UFO_damaged.gif")
        return 0


class Plane(BaseBoss):
    def __init__(self):
        super().__init__("../image/plane.gif", health=60, bonus_points=40)
        self.set_up_bullet()

    def set_up_bullet(self):
        for i in range(0, 20):
            alien = Alien()
            self.bullets.append(alien)

    def spawn(self):
        if self.ycor() == INITIAL_ENEMY_POSITION:
            self.goto(0, 450)
            return
        elif not (235 <= self.ycor() <= 236):
            self.forward(0.2)
            return
        self.spawned = True
        self.attackable = True

    def shoot(self, *args):
        self.timer += 1
        if not self.attackable:
            return
        if self.timer % 30 == 0:
            for alien in self.bullets:
                if alien.ycor() == INITIAL_BULLET_POSITION:
                    alien.goto(random.choice(alien.ALIEN_POSITION))
                    if alien.xcor() < 0:
                        alien.left(random.randint(0, 70))
                    else:
                        alien.right(random.randint(0, 70))
                    break

        for alien in self.bullets:
            if self.ycor() != INITIAL_BULLET_POSITION:
                alien.move()

        # Return Alien
        for alien in self.bullets:
            if alien.ycor() != INITIAL_BULLET_POSITION and alien.ycor() < -300:
                alien.goto(INITIAL_BULLET_POSITION, INITIAL_BULLET_POSITION)
                alien.setheading(-90)

    def check_direct_collision(self, player_xcor, player_ycor):
        if player_ycor >= 166:
            return True
        elif player_ycor >= 74 and abs(player_ycor) <= 60:
            return True
        return False

    def process_player_bullet(self, player_bullet_xcor, player_bullet_ycor):
        if not self.attackable:
            return 0

        if self.timer > self.shape_reset_mark + 10:
            self.shape("../image/plane.gif")

        if self.distance((player_bullet_xcor, player_bullet_ycor)) < 70:
            return self.damage("../image/plane_damaged.gif")
        return 0


class Dragon(BaseBoss):
    def __init__(self):
        super().__init__(image_url="../image/dragon.gif", health=85, bonus_points=60)
        self.state = "spawn" # fluctuate_up, fluctuate_down, retreat, launch, spawn, shoot
        self.fire = None
        self.alpha = None
        self.set_up_bullet()

    def set_up_bullet(self):
        for i in range(0, 7):
            asteroid = Asteroid()
            self.bullets.append(asteroid)

        self.fire = Fire()

    def spawn(self):
        if self.ycor() == INITIAL_ENEMY_POSITION:
            self.goto(0, 650)
            return True
        elif not (270 <= self.ycor() <= 271):
            if not self.spawned:
                self.forward(0.2)
            else:
                self.forward(1)
            return True
        self.state = "fluctuate_up"
        self.attackable = True
        self.spawned = True

    def move(self, *args):
        if self.timer % 2500 == 0 and self.timer != 0:
            self.state = "launch"

        if self.state == "retreat":
            self.retreat()
        elif self.state == "launch":
            player_xcor = args[0]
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
        except:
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

    def shoot(self, *args):
        self.timer += 1
        if not self.attackable:
            return
        if self.state == "fluctuate_up" or self.state == "fluctuate_down":
            player_xcor = args[0]
            player_ycor = args[1]
            if self.timer % 40 == 0:
                for asteroid in self.bullets:
                    # Get heading
                    if asteroid.ycor() == INITIAL_BULLET_POSITION:
                        asteroid.goto(random.choice(asteroid.POSITION_LIST))
                        asteroid.get_alpha(player_xcor, player_ycor)
                        break

            for asteroid in self.bullets:
                if asteroid.ycor() != INITIAL_BULLET_POSITION:
                    asteroid.move()

                # Reset
                if asteroid.ycor() < -300:
                    asteroid.reset_bullet()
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
        if not self.attackable:
            return 0
        if self.timer > self.shape_reset_mark + 10:
            self.shape("../image/dragon.gif")

        # Check My Bullet Hitting the Dragon
        if ((player_bullet_ycor - self.ycor() > -85 and abs(player_bullet_xcor - self.xcor()) <= 273) or
                (-335 < player_bullet_ycor - self.ycor() < -85 and abs(player_bullet_xcor - self.xcor()) <= 39)):
            return self.damage("../image/dragon_damaged.gif")

        #Check My Bullet hitting the Asteroid
        for asteroid in self.bullets:
            if abs(asteroid.distance((player_bullet_xcor, player_bullet_ycor))) <= 65:
                asteroid.reset_bullet()
                return -1
        return 0