from turtle import Turtle
import numpy
import random
from sourcecode.trajectory.bullet import BasicBullet, INITIAL_BULLET_POSITION, Alien

INITIAL_ENEMY_POSITION = 2000


class BaseEnemy(Turtle):
    def __init__(self, image_url):
        super().__init__()
        self.set_up_data(image_url)
        self.bullets = []
        self.spawned = False
        self.attackable = False

    def set_up_data(self, image_url):
        self.shape(image_url)
        self.penup()
        self.setheading(-90)
        self.goto(INITIAL_ENEMY_POSITION, INITIAL_ENEMY_POSITION)

    def reset_bullets(self):
        for bullet in self.bullets:
            if abs(bullet.ycor()) > 300:
                bullet.reset_bullet()

    def spawn(self):
        raise NotImplementedError

    def move(self):
        raise NotImplementedError

    def shoot(self):
        raise NotImplementedError

    def die(self):
        raise NotImplementedError

    def check_own_bullet_collision(self, player_xcor, player_ycor):
        raise NotImplementedError

    def check_direct_collision(self, player_xcor, player_ycor):
        raise NotImplementedError

    def process_player_bullet(self, player_bullet_xcor, player_bullet_ycor):
        raise NotImplementedError

    def is_alive(self):
        pass

class BasicEnemy(BaseEnemy):
    def __init__(self):
        super().__init__("../image/enemy_1.gif")
        self.set_up_bullet()
        self.health = 1
        self.BULLET_INTERVAL = random.randint(90,110)
        self.can_shoot = True

    def set_up_bullet(self):
        for i in range(0, 3):
            bullet = BasicBullet(type='enemy')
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

    def shoot(self):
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

    def check_own_bullet_collision(self, player_xcor, player_ycor):
        for bullet in self.bullets:
            if abs(bullet.distance((player_xcor, player_ycor))) <= 22:
                return True
            elif 22 < abs(bullet.distance((player_xcor, player_ycor))) <= 33:
                if -15 < bullet.ycor() - player_ycor <= 0:
                    return True
        return False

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

    def shoot(self):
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


class UFO(BaseEnemy):
    def __init__(self):
        super().__init__("../image/big_UFO.gif")
        self.current_health = 70
        self.bonus_points = 20
        self.start = True
        self.timer = 0
        self.shape_reset_mark = 0
        self.BULLET_INTERVAL = 30
        self.set_up_bullets()

    def set_up_bullets(self):
        for i in range(0, 20):
            bullet = BasicBullet(type='enemy')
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

    def shoot(self):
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

    def die(self):
        self.goto(INITIAL_ENEMY_POSITION, INITIAL_ENEMY_POSITION)
        self.attackable = False
        for bullet in self.bullets:
            bullet.reset_bullet()


    def check_own_bullet_collision(self, player_xcor, player_ycor):
        for bullet in self.bullets:
            if abs(bullet.distance((player_xcor, player_ycor))) <= 22:
                return True
            elif 22 < abs(bullet.distance((player_xcor, player_ycor))) <= 33:
                if -15 < bullet.ycor() - player_ycor <= 0:
                    return True
        return False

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
            self.current_health -= 1
            self.shape("../image/big_UFO_damaged.gif")
            self.shape_reset_mark = self.timer
            if self.current_health <= 0:
                self.die()
                return self.bonus_points
            return 1
        return 0

    def is_alive(self):
        if self.current_health <= 0:
            return False
        return True

class Plane(BaseEnemy):
    def __init__(self):
        super().__init__("../image/plane.gif")

    def spawn(self):
        if self.ycor() == INITIAL_ENEMY_POSITION:
            self.goto(0, 450)
            return
        elif not (235 <= self.ycor() <= 236):
            self.forward(0.2)
            return
        self.spawned = True
        self.attackable = True

    def move(self):
        raise NotImplementedError

    def shoot(self):
        raise NotImplementedError

    def die(self):
        raise NotImplementedError

    def check_own_bullet_collision(self, player_xcor, player_ycor):
        raise NotImplementedError

    def check_direct_collision(self, player_xcor, player_ycor):
        raise NotImplementedError

    def process_player_bullet(self, player_bullet_xcor, player_bullet_ycor):
        raise NotImplementedError

    def is_alive(self):
        pass
