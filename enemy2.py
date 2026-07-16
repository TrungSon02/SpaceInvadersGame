from turtle import Turtle
import numpy
import random
from bullet import BasicBullet, INITIAL_BULLET_POSITION

INITIAL_ENEMY_POSITION = 2000


class BaseEnemy(Turtle):
    def __init__(self, image_url):
        super().__init__()
        self.set_up_data(image_url)

    def set_up_data(self, image_url):
        self.shape(image_url)
        self.penup()
        self.setheading(-90)
        self.goto(INITIAL_ENEMY_POSITION, INITIAL_ENEMY_POSITION)

    def move(self):
        raise NotImplementedError

    def shoot(self):
        raise NotImplementedError

    def reset_bullets(self):
        raise NotImplementedError

    def die(self):
        raise NotImplementedError

    def take_damage(self):
        pass

    def check_own_bullet_collision(self, player_xcor, player_ycor):
        raise NotImplementedError

    def check_direct_collision(self, player_xcor, player_ycor):
        raise NotImplementedError

    def process_player_bullet(self, player_bullet_xcor, player_bullet_ycor):
        raise NotImplementedError


class BasicEnemy(BaseEnemy):
    def __init__(self):
        super().__init__("image/enemy_1.gif")
        self.bullets = []
        self.set_up_bullet()
        self.health = 1
        self.BULLET_INTERVAL = random.randint(90,110)
        self.can_shoot = True
        self.spawn()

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
        if round(self.ycor()) % self.BULLET_INTERVAL == 0 and self.ycor() < 300:
            if self.can_shoot:
                for bullet in self.bullets:
                    if bullet.ycor() == INITIAL_BULLET_POSITION:
                        bullet.goto(self.xcor(), self.ycor())
                        break
                self.can_shoot = False
        else:
            self.can_shoot = True

        for bullet in self.bullets:
            if bullet.ycor() != INITIAL_BULLET_POSITION:
                bullet.move()

    def reset_bullets(self):
        for bullet in self.bullets:
            if abs(bullet.ycor()) > 300:
                bullet.reset_bullet()
    def die(self):
        self.spawn()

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
            self.die()
            return self.health
        return 0



class BasicWave:
    def __init__(self):
        self.enemies = []
        self.set_up_data()

    def set_up_data(self):
        for i in range(0, 25):
            enemy = BasicEnemy()
            self.enemies.append(enemy)

    def move(self, *args):
        for enemy in self.enemies:
            enemy.move(*args)

    def shoot(self):
        for enemy in self.enemies:
            enemy.shoot()

    def reset_bullets(self):
        for enemy in self.enemies:
            enemy.reset_bullets()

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

