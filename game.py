import time
from turtle import Screen
from player import Player, Bullet, INITIAL_BULLET_POSITION
from enemy2 import BasicWave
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
        self.process_game()

    def set_up_screen(self):
        self.screen.bgcolor('black')
        self.screen.title('Space Invaders Shooter')
        self.screen.setup(width=SCREEN_SIZE, height=SCREEN_SIZE)
        self.screen.tracer(0)
        self.screen.addshape("image/spaceship.gif")
        self.screen.addshape("image/enemy_1.gif")
        self.screen.addshape("image/boss1.gif")
        self.screen.addshape("image/boss1_damaged.gif")
        self.screen.addshape("image/alien.gif")
        self.screen.addshape("image/big_UFO.gif")
        self.screen.addshape("image/big_UFO_damaged.gif")
        self.screen.addshape("image/dragon.gif")
        self.screen.addshape("image/fire.gif")
        self.screen.addshape("image/boss3_damaged.gif")
        self.screen.addshape("image/asteroid.gif")

    def set_up_enemy(self):
        basic_wave = BasicWave()
        self.enemies.append(basic_wave)

    def process_game(self):
        timer = 0
        is_winning = None
        while is_winning is None:
            time.sleep(0.007)
            self.screen.update()
            timer = timer + 1

            #Player Part
            self.player.move()


            ######################
            #Check to change mode
            ######################

            #Enemy Part
            self.enemies[self.current_enemy_id].move(self.player.xcor(), self.player.ycor())
            self.enemies[self.current_enemy_id].shoot()
            self.enemies[self.current_enemy_id].reset_bullets()

            # Player - Enemy interaction
            if self.enemies[self.current_enemy_id].check_own_bullet_collision(self.player.xcor(), self.player.ycor()) or self.enemies[self.current_enemy_id].check_direct_collision(self.player.xcor(), self.player.ycor()):
                is_winning = False

            #for bullet in
            #score += self.enemies[self.current_enemy_id].process_player_bullet(bullet.xcor(), bullet.ycor())
            #self.scoreboard.update_score(score)





