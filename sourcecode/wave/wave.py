from sourcecode.enemy.basic_enemy import BasicEnemy
from sourcecode.enemy.ufo import UFO
from sourcecode.enemy.plane import Plane
from sourcecode.enemy.dragon import Dragon

class BaseWave:
    def __init__(self):
        self.spawned = False

    def spawn(self):
        raise NotImplementedError

    def move(self, player_xcor, player_ycor):
        pass

    def shoot(self, player_xcor, player_ycor):
        raise NotImplementedError

    def check_own_bullet_collision(self, player_xcor, player_ycor):
        raise NotImplementedError

    def check_direct_collision(self, player_xcor, player_ycor):
        raise NotImplementedError

    def process_player_bullet(self, player_bullet_xcor, player_bullet_ycor):
        raise NotImplementedError

    def is_alive(self):
        raise NotImplementedError


class BasicWave(BaseWave):
    def __init__(self):
        super().__init__()
        self.enemies = []
        self.timer = 0
        self.is_boss = False
        self.set_up_data()

    def set_up_data(self):
        for i in range(0, 25):
            enemy = BasicEnemy()
            self.enemies.append(enemy)

    def spawn(self):
        self.timer = 0
        for enemy in self.enemies:
            enemy.spawn()
        self.spawned = True


    def move(self, player_xcor, player_ycor):
        for enemy in self.enemies:
            enemy.move(player_xcor, player_ycor)

    def shoot(self, player_xcor, player_ycor):
        for enemy in self.enemies:
            enemy.get_a_bullet_to_ready(player_xcor, player_ycor)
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


class SingleBossWave(BaseWave):
    def __init__(self, boss):
        super().__init__()
        self.boss = boss
        self.is_boss = True

    def spawn(self):
        if self.boss.spawn():
            self.spawned = True

    def move(self, player_xcor, player_ycor):
        self.boss.move(player_xcor, player_ycor)


    def shoot(self, player_xcor, player_ycor):
        if not self.boss.attackable:
            return
        self.boss.get_a_bullet_to_ready(player_xcor, player_ycor)
        self.boss.shoot()

    def check_own_bullet_collision(self, player_xcor, player_ycor):
        return self.boss.check_own_bullet_collision(player_xcor, player_ycor)

    def check_direct_collision(self, player_xcor, player_ycor):
        return self.boss.check_direct_collision(player_xcor, player_ycor)

    def process_player_bullet(self, player_bullet_xcor, player_bullet_ycor):
        return self.boss.process_player_bullet(player_bullet_xcor, player_bullet_ycor)

    def is_alive(self):
        return self.boss.is_alive()

class UFOWave(SingleBossWave):
    def __init__(self):
        super().__init__(UFO())

class PlaneWave(SingleBossWave):
    def __init__(self):
        super().__init__(Plane())


class DragonWave(SingleBossWave):
    def __init__(self):
        super().__init__(Dragon())

    def shoot(self, player_xcor, player_ycor): # LATER
        if not self.boss.attackable:
            return
        self.boss.shoot_at_player(player_xcor, player_ycor)

    def move(self, player_xcor, player_ycor):
        super().move(player_xcor, player_ycor)
        if self.boss.is_phase_completed():
            self.boss.change_phase()
