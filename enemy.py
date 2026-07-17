from turtle import Turtle
import random
import numpy

INITIAL_ENEMY_POSITION = 2000
ALIEN_POSITION = [(-221, 156), (-186, 160), (-160, 179), (-139, 174), (-82, 172), (221, 156), (186, 160), (160, 179), (139, 174), (82, 172)]
class Enemy(Turtle):
    def __init__(self):
        super().__init__()
        self.shape("image/enemy_1.gif")
        self.penup()
        self.setheading(-90)
        self.goto(random.randint(-250,250), random.randint(320, 1500))

    def move(self):
        self.forward(0.5)


class Boss1(Turtle):
    def __init__(self):
        super().__init__()
        self.shape("image/plane.gif")
        self.penup()
        self.setheading(-90)
        self.goto(INITIAL_ENEMY_POSITION, INITIAL_ENEMY_POSITION)
        self.health = 100

    def spawn(self):
        if self.ycor() == INITIAL_ENEMY_POSITION:
            self.goto(0,450)
            return True
        elif not (235 <= self.ycor() <= 236):
            self.forward(0.2)
            return True
        return False

class Alien(Turtle):
    def __init__(self):
        super().__init__()
        self.shape("image/alien.gif")
        self.penup()
        self.setheading(-90)
        self.goto(INITIAL_ENEMY_POSITION, INITIAL_ENEMY_POSITION)

    def move(self):
        if self.ycor() != INITIAL_ENEMY_POSITION: # NOTE: I REMOVE THIS PART IN BULLET
            self.forward(2.5)

class Boss2(Turtle):
    def __init__(self):
        super().__init__()
        self.shape("image/big_UFO.gif")
        self.penup()
        self.setheading(-90)
        self.goto(INITIAL_ENEMY_POSITION, INITIAL_ENEMY_POSITION)
        self.health = 80
        self.start = True

    def spawn(self):
        if self.ycor() == INITIAL_ENEMY_POSITION:
            self.goto(0,450)
            return True
        elif not (235 <= self.ycor() <= 236):
            self.forward(0.2)
            return True
        return False

    def move(self):
        if self.start:
            self.start = False
            self.setheading(0)
        if self.xcor() < -220:
            self.setheading(0)
        elif self.xcor() > 220:
            self.setheading(180)
        self.forward(0.4)

class Boss3(Turtle):
    def __init__(self):
        super().__init__()
        self.shape("image/dragon.gif")
        self.penup()
        self.setheading(-90)
        self.goto(INITIAL_ENEMY_POSITION, INITIAL_ENEMY_POSITION)
        self.health = 150
        self.spawn_complete = False
        self.state = None
        self.alpha = None
        self.first_encounter = True

    def spawn(self):
        if self.ycor() == INITIAL_ENEMY_POSITION:
            self.goto(0,650)
            return True
        elif not (270 <= self.ycor() <= 271):
            if self.first_encounter:
                self.forward(0.2)
            else:
                self.forward(1)
            return True
        self.first_encounter = False
        self.spawn_complete = True

    def fluctuate(self, choice):
        if choice == "down":
            self.setheading(-90)
            self.forward(0.1)
        elif choice == "up":
            self.setheading(90)
            self.forward(0.1)


    def launch_preparation(self):
        if self.ycor() < 600 and self.heading() != 270:
            self.forward(1)
            return "incomplete"
        else:
            self.setheading(-90)
            if 290 <= self.ycor():
                self.forward(10)
                return "incomplete"
            else:
                return "complete"

    def get_alpha(self, player_x):
        try:
            self.alpha = numpy.arctan(abs(600-self.ycor()) / abs(player_x-self.xcor())) * 180 / 3.14
        except:
            self.alpha = 90
        if self.xcor() > player_x:
            self.alpha = 180 - self.alpha
        self.setheading(self.alpha)

    def retreat(self):
        self.setheading(90)
        if self.ycor() < 650:
            self.forward(5)
        else:
            self.goto(INITIAL_ENEMY_POSITION, INITIAL_ENEMY_POSITION)
            self.spawn_complete = False
            self.setheading(-90)
            self.state = None


class Fire(Turtle):
    def __init__(self):
        super().__init__()
        self.shape("image/fire.gif")
        self.penup()
        self.setheading(-90)
        self.goto(INITIAL_ENEMY_POSITION, INITIAL_ENEMY_POSITION)

    def move(self, x, y):
        if self.ycor() == INITIAL_ENEMY_POSITION:
            self.goto(x, y-310)
        else:
            self.forward(3)

class Asteroid(Turtle):
    def __init__(self):
        super().__init__()
        self.shape("image/asteroid.gif")
        self.penup()
        self.goto(INITIAL_ENEMY_POSITION, INITIAL_ENEMY_POSITION)
        self.position_list = [(-249, 163), (-121, 185), (106, 180), (217, 156)]
        self.alpha = None

    def get_alpha(self, x, y):
        try:
            self.alpha = numpy.arctan(abs(y - self.ycor()) / abs(x - self.xcor())) * 180 / 3.14
        except:
            self.alpha = 90

        if self.xcor() < x:
            self.alpha = -self.alpha
        else:
            self.alpha = -(180 - self.alpha)
        self.setheading(self.alpha)

    def move(self):
        if self.ycor() != INITIAL_ENEMY_POSITION:
            self.forward(3)