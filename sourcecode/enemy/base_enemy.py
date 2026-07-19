from turtle import Turtle
from sourcecode.trajectory.base_bullet import INITIAL_BULLET_POSITION

INITIAL_ENEMY_POSITION = 2000


class BaseEnemy(Turtle):
    def __init__(self, image_url):
        super().__init__()
        self.set_up_data(image_url)
        self.bullets = []

    def set_up_data(self, image_url):
        self.shape(image_url)
        self.penup()
        self.setheading(-90)
        self.goto(INITIAL_ENEMY_POSITION, INITIAL_ENEMY_POSITION)

    def get_a_bullet_to_ready(self, ready_xcor, ready_ycor):
        for bullet in self.bullets:
            if bullet.ycor() == INITIAL_BULLET_POSITION:
                bullet.goto(ready_xcor, ready_ycor)
                return

    def move_bullets(self):
        for bullet in self.bullets:
            if bullet.ycor() != INITIAL_BULLET_POSITION:
                bullet.move()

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

    def move(self, player_xcor, player_ycor):
        pass

    def shoot(self):
        self.move_bullets()
        self.reset_bullets()

    def die(self):
        raise NotImplementedError

    def check_direct_collision(self, player_xcor, player_ycor):
        raise NotImplementedError

    def process_player_bullet(self, player_bullet_xcor, player_bullet_ycor):
        raise NotImplementedError
