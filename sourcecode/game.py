import time
from turtle import Screen
from sourcecode.player.player import Player
from sourcecode.enemy.enemy import BasicWave, UFO, Plane, Dragon
from scoreboard import ScoreBoard


SCREEN_SIZE = 600

class Game:
    def __init__(self):
        self.screen = Screen()
        self.enemies = []
        self.set_up_screen()
        self.player = Player(self.screen)
        self.set_up_enemy()
        self.scoreboard = ScoreBoard()
        self.current_enemy_id = 0
        self.is_winning = None

        self.process_game()

    def set_up_screen(self):
        self.screen.bgcolor('black')
        self.screen.title('Space Invaders Shooter')
        self.screen.setup(width=SCREEN_SIZE, height=SCREEN_SIZE)
        self.screen.tracer(0)
        self.screen.addshape("../image/spaceship.gif")
        self.screen.addshape("../image/enemy_1.gif")
        self.screen.addshape("../image/plane.gif")
        self.screen.addshape("../image/plane_damaged.gif")
        self.screen.addshape("../image/alien.gif")
        self.screen.addshape("../image/big_UFO.gif")
        self.screen.addshape("../image/big_UFO_damaged.gif")
        self.screen.addshape("../image/dragon.gif")
        self.screen.addshape("../image/fire.gif")
        self.screen.addshape("../image/dragon_damaged.gif")
        self.screen.addshape("../image/asteroid.gif")

    def set_up_enemy(self):
        basic_wave = BasicWave()
        self.enemies.append(basic_wave)

        ufo = UFO()
        self.enemies.append(ufo)
        self.enemies.append(basic_wave)

        plane = Plane()
        self.enemies.append(plane)
        self.enemies.append(basic_wave)

        dragon = Dragon()
        self.enemies.append(dragon)
        self.enemies.append(basic_wave)

    def change_mode(self):
        self.current_enemy_id = self.current_enemy_id + 1
        if self.current_enemy_id == len(self.enemies):
            self.is_winning = True


    def process_game(self):
        timer = 0
        while self.is_winning is None:
            time.sleep(0.007)
            self.screen.update()
            timer = timer + 1

            #Player Part
            self.player.move()
            if self.enemies[self.current_enemy_id].spawned:
                self.player.shoot()

            #Enemy Part
            if not self.enemies[self.current_enemy_id].spawned:
                self.enemies[self.current_enemy_id].spawn()
            else:
                self.enemies[self.current_enemy_id].move(self.player.xcor(), self.player.ycor())
                self.enemies[self.current_enemy_id].shoot(self.player.xcor(), self.player.ycor())

                # Player - Enemy interaction
                if self.enemies[self.current_enemy_id].check_own_bullet_collision(self.player.xcor(), self.player.ycor()) or self.enemies[self.current_enemy_id].check_direct_collision(self.player.xcor(), self.player.ycor()):
                    self.is_winning = False

                for bullet in self.player.bullets:
                    point = self.enemies[self.current_enemy_id].process_player_bullet(bullet.xcor(), bullet.ycor())
                    if point > 0:
                        bullet.reset_bullet()
                        self.scoreboard.update_score(point)

            # Change Mode
            if not self.enemies[self.current_enemy_id].is_alive():
                self.change_mode()

        if not self.is_winning:
            self.scoreboard.lose()
        else:
            self.scoreboard.win()

        self.screen.mainloop()


