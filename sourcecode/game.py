import time
from turtle import Screen
from sourcecode.player.player import Player
from sourcecode.wave.wave import BasicWave, UFOWave, PlaneWave, DragonWave
from sourcecode.scoreboard.scoreboard import ScoreBoard


SCREEN_SIZE = 600


class Game:
    def __init__(self):
        self.screen = Screen()
        self.waves = []
        self.set_up_screen()
        self.player = Player(self.screen)
        self.set_up_enemy()
        self.scoreboard = ScoreBoard()
        self.current_wave_id = 0
        self.is_winning = None
        self.is_announced = False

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
        self.waves.append(basic_wave)

        ufo_wave = UFOWave()
        self.waves.append(ufo_wave)
        self.waves.append(basic_wave)

        plane_wave = PlaneWave()
        self.waves.append(plane_wave)
        self.waves.append(basic_wave)

        dragon_wave = DragonWave()
        self.waves.append(dragon_wave)
        self.waves.append(basic_wave)

    def change_mode(self):
        self.current_wave_id = self.current_wave_id + 1
        if self.current_wave_id == len(self.waves):
            self.is_winning = True

    def process_game(self):
        timer = 0
        while self.is_winning is None:
            time.sleep(0.007)
            self.screen.update()
            timer = timer + 1

            # Player Part
            self.player.move()
            if self.waves[self.current_wave_id].spawned:
                self.player.shoot()

            # Enemy Part
            if not self.waves[self.current_wave_id].spawned:
                self.waves[self.current_wave_id].spawn()
                if self.waves[self.current_wave_id].is_boss and not self.is_announced:
                    self.scoreboard.boss_announcement()
                    self.is_announced = True
            else:
                self.waves[self.current_wave_id].move(self.player.xcor(), self.player.ycor())
                self.waves[self.current_wave_id].shoot(self.player.xcor(), self.player.ycor())

                # Player - Enemy interaction
                if self.waves[self.current_wave_id].check_own_bullet_collision(self.player.xcor(), self.player.ycor()) or self.waves[self.current_wave_id].check_direct_collision(self.player.xcor(), self.player.ycor()):
                    self.is_winning = False

                for bullet in self.player.bullets:
                    point = self.waves[self.current_wave_id].process_player_bullet(bullet.xcor(), bullet.ycor())
                    if point != 0:
                        bullet.reset_bullet()
                        if point > 0:
                            self.scoreboard.update_score(point)

            # Change Mode
            if not self.waves[self.current_wave_id].is_alive():
                self.change_mode()
                self.player.reset_all_bullets()
                self.is_announced = False

        if not self.is_winning:
            self.scoreboard.lose()
        else:
            self.scoreboard.win()

        self.screen.mainloop()
