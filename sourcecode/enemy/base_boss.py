from sourcecode.enemy.base_enemy import BaseEnemy, INITIAL_ENEMY_POSITION


class BaseBoss(BaseEnemy):
    def __init__(self, image_url, health, bonus_points):
        super().__init__(image_url)
        self.attackable = False
        self.current_health = health
        self.bonus_points = bonus_points
        self.shape_reset_mark = 0
        self.timer = 0

    def shoot(self):
        self.timer += 1
        super().shoot()

    def reset_boss_shape(self, image_url):
        if self.timer > self.shape_reset_mark + 10:
            self.shape(image_url)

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
