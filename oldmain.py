boss1 = Boss1()
boss2 = Boss2()
boss3 = Boss3()
fire = Fire()


my_bullet = []
all_enemies = []
enemy_bullets = []
all_aliens = []
all_asteroids = []


for i in range(0, 25):
    bullet = Bullet()
    my_bullet.append(bullet)

for i in range(0, 25): #Done
    enemy = Enemy()
    all_enemies.append(enemy)

for i in range(0, 50): # Done
    red_bullet = Bullet(type='enemy1')
    enemy_bullets.append(red_bullet)

for i in range(0, 20):
    alien = Alien()
    all_aliens.append(alien)

for i in range(0, 4):
    asteroid = Asteroid()
    all_asteroids.append(asteroid)


def reset_bullet(bullet_list): #Done with enemy
    for bullet in bullet_list:
        if abs(bullet.ycor()) > 300:
            bullet.goto(INITIAL_BULLET_POSITION, INITIAL_BULLET_POSITION)


def move_bullet(bullet_list): #Done with enemy
    for bullet in bullet_list:
        if bullet.ycor() != INITIAL_BULLET_POSITION:
            bullet.move()


timer = 0
boss_hit = 0
shape_reset_mark = 0
enemy_bullet_interval = 100
upcoming_boss = 0
boss3_asteroid_speed = 0
score = 0

is_winning = None
mode = "basic"

boss3_state = "up"

while is_winning is None:
    if timer % 2500 == 0 and mode == "basic":
        if upcoming_boss == 3:
            is_winning = True
            pass
        else:
            mode = all_bosses[upcoming_boss]

    # check my Bullet Collision -> NEED GAME's update
    for bullet in my_bullet:
        for enemy in all_enemies:
            if abs(bullet.distance(enemy)) < 40:
                bullet.goto(INITIAL_BULLET_POSITION, INITIAL_BULLET_POSITION)
                enemy.goto(random.randint(-250, 250), random.randint(300, 1500))
                scoreboard.update_score(1)

    elif mode == "boss1":
        #Shooting boss
        if not boss1.spawn():
            #Reset back the shape of the boss
            if timer > shape_reset_mark + 10:
                boss1.shape("image/boss1.gif")

            for bullet in my_bullet:
                #Boss hit
                if bullet.distance(boss1) < 70:
                    boss1.shape("image/boss1_damaged.gif")
                    shape_reset_mark = timer
                    boss_hit = boss_hit + 1
                    scoreboard.update_score(1)
                    bullet.goto(INITIAL_BULLET_POSITION, INITIAL_BULLET_POSITION)

            #check colision with boss
            if player.ycor() >= 166:
                is_winning = False
            elif player.ycor() >= 74 and abs(player.xcor()) <= 60:
                is_winning = False

            #Shoot Alien
            if timer % 30 == 0:
                for alien in all_aliens:
                    if alien.ycor() == INITIAL_ENEMY_POSITION:
                        alien.goto(random.choice(ALIEN_POSITION))
                        if alien.xcor() < 0:
                            alien.left(random.randint(0, 70))
                        else:
                            alien.right(random.randint(0, 70))
                        break

            #Move Alien
            for alien in all_aliens:
                alien.move()

            #Check Collision with Alien
            for alien in all_aliens:
                if abs(alien.distance(player)) <= 27:
                    is_winning = False
                elif 27 < abs(alien.distance(player)) < 40 and abs(alien.ycor() - player.ycor()) <= 10:
                    print(alien.distance(player), abs(player.ycor() - alien.ycor()))
                    is_winning = False

            #Return Alien
            for alien in all_aliens:
                if alien.ycor() != INITIAL_ENEMY_POSITION and alien.ycor() < -300:
                    alien.goto(INITIAL_ENEMY_POSITION, INITIAL_ENEMY_POSITION)
                    alien.setheading(-90)

            #Boss killed
            if boss_hit >= boss1.health:
                boss1.goto(INITIAL_ENEMY_POSITION, INITIAL_ENEMY_POSITION)
                mode = "basic"
                boss1.shape("image/boss1.gif")
                boss_hit = 0
                timer = timer % 50
                upcoming_boss = upcoming_boss + 1
                scoreboard.update_score(20)

                for alien in all_aliens:
                    alien.goto(INITIAL_ENEMY_POSITION, INITIAL_ENEMY_POSITION)
    elif mode == "boss2":
        if not boss2.spawn():
            boss2.move()
            #Retrieve Boss Original Shape
            if timer > shape_reset_mark + 10:
                boss2.shape("image/big_UFO.gif")

            #Get Enemy Bullet
            if timer % 30 == 0:
                for enemy_bullet in enemy_bullets:
                    if enemy_bullet.ycor() == INITIAL_BULLET_POSITION:
                        enemy_bullet.goto(random.randint(round(boss2.xcor()) - 65, round(boss2.xcor()) + 65), 159)
                        break

            #Shoot Enemy Bullet
            for enemy_bullet in enemy_bullets:
                if enemy_bullet.ycor() != INITIAL_BULLET_POSITION:
                    enemy_bullet.move()

            #Check Bullet hitting Boss
            for bullet in my_bullet:
                if abs(bullet.distance(boss2)) < 130:
                    boss_hit = boss_hit + 1
                    bullet.goto(INITIAL_BULLET_POSITION, INITIAL_BULLET_POSITION)
                    boss2.shape("image/big_UFO_damaged.gif")
                    shape_reset_mark = timer
                    scoreboard.update_score(1)

            #Check Player - Boss collision
            if player.distance(boss2) < 110:
                is_winning = False

            #Boss killed
            if boss_hit >= boss2.health:
                boss2.goto(INITIAL_ENEMY_POSITION, INITIAL_ENEMY_POSITION)
                mode = "basic"
                boss2.shape("image/big_UFO.gif")
                boss_hit = 0
                timer = timer % 50
                upcoming_boss = upcoming_boss + 1
                scoreboard.update_score(30)
                boss2.start = True

                for red_bullet in enemy_bullets:
                    red_bullet.goto(INITIAL_BULLET_POSITION, INITIAL_BULLET_POSITION)
    elif mode == "boss3":
        # Check My Bullet's Collision
        for bullet in my_bullet:
            hit = False
            if bullet.ycor() - boss3.ycor() > -85 and abs(bullet.xcor() - boss3.xcor()) <= 273:
                hit = True
            elif -335 < bullet.ycor() - boss3.ycor() < -85 and abs(bullet.xcor() - boss3.xcor()) <= 39:
                hit = True
            if hit:
                if not boss3.first_encounter:
                    boss_hit = boss_hit + 1
                    scoreboard.update_score(1)
                    boss3.shape("image/boss3_damaged.gif")
                bullet.goto(INITIAL_BULLET_POSITION, INITIAL_BULLET_POSITION)
                shape_reset_mark = timer

        # Reset SHape after getting hit
        if timer > shape_reset_mark + 10:
            boss3.shape("image/dragon.gif")

        # Check Collision with Boss
        if player.ycor() - boss3.ycor() > -97 and abs(player.xcor() - boss3.xcor()) <= 285:
            print("Case 1")
            is_winning = False
        elif -347 < player.ycor() - boss3.ycor() < -319 and abs(player.xcor() - boss3.xcor()) <= 30:
            print("Case 2")
            is_winning = False
        elif -319 < player.ycor() - boss3.ycor() < -303 and abs(player.xcor() - boss3.xcor()) <= 45:
            print("Case 3")
            is_winning = False
        elif -303 < player.ycor() - boss3.ycor() < -267 and abs(player.xcor() - boss3.xcor()) <= 50:
            print("Case 4")
            is_winning = False
        elif -267 < player.ycor() - boss3.ycor() < -234 and abs(player.xcor() - boss3.xcor()) <= 64:
            print("Case 5")
            is_winning = False
        elif -234 < player.ycor() - boss3.ycor() < -97 and abs(player.xcor() - boss3.xcor()) <= 80:
            print("Case 6")
            is_winning = False

        #Boss Killed
        if boss_hit >= boss3.health:
            boss3.goto(INITIAL_ENEMY_POSITION, INITIAL_ENEMY_POSITION)
            mode = "basic"
            boss3.shape("image/dragon.gif")
            boss_hit = 0
            timer = timer % 50
            upcoming_boss = upcoming_boss + 1
            scoreboard.update_score(50)

            for asteroid in all_asteroids:
                asteroid.goto(INITIAL_ENEMY_POSITION, INITIAL_ENEMY_POSITION)

        #Spawning
        if not boss3.spawn_complete:
            boss3.spawn()
        else:
            #Fluctuate the Dragon
            if boss3.state is None:
                boss3.fluctuate(boss3_state)
                if timer % 100 == 0:
                    if boss3_state == "up":
                        boss3_state = "down"
                    elif boss3_state == "down":
                        boss3_state = "up"

                if timer % max(40 - boss3_asteroid_speed, 10) == 0:
                    for asteroid in all_asteroids:
                        #Get heading
                        if asteroid.ycor() == INITIAL_ENEMY_POSITION:
                            asteroid.goto(random.choice(asteroid.position_list))
                            asteroid.get_alpha(player.xcor(), player.ycor())
                            break

                for asteroid in all_asteroids:
                    #Move
                    asteroid.move()

                    #Reset
                    if asteroid.ycor() < -300:
                        asteroid.goto(INITIAL_ENEMY_POSITION, INITIAL_ENEMY_POSITION)

                    #Destroy Asteriod
                    for bullet in my_bullet:
                        if abs(bullet.distance(asteroid)) <= 65:
                            bullet.goto(INITIAL_BULLET_POSITION, INITIAL_BULLET_POSITION)
                            asteroid.goto(INITIAL_ENEMY_POSITION, INITIAL_ENEMY_POSITION)

                    #Check hit player
                    for asteroid in all_asteroids:
                        if abs(asteroid.distance(player)) <= 77:
                            is_winning = False

            #Get the alpha, prepare for launch
            if timer % 2500 == 0 and boss3.state is None:
                boss3.get_alpha(player.xcor())
                boss3.state = "launch"
                boss3_asteroid_speed = boss3_asteroid_speed + 1
                for asteroid in all_asteroids:
                    asteroid.goto(INITIAL_ENEMY_POSITION, INITIAL_ENEMY_POSITION)

            #Launch and SHoot Fireball
            if boss3.state == "launch":
                if boss3.launch_preparation() == "complete":
                    fire.move(boss3.xcor(), boss3.ycor())
                    if fire.ycor() < -300:
                        fire.goto(INITIAL_ENEMY_POSITION, INITIAL_ENEMY_POSITION)
                        boss3.state = "retreat"

            if boss3.state == "retreat":
                boss3.retreat()

            #Check Collision with Fire
            if abs(player.ycor() - fire.ycor()) <= 18 and abs(player.distance(fire)) <= 73:
                is_winning = False
            elif abs(player.distance(fire)) <= 65:
                is_winning = False

    # My Bullet
    if timer % 50 == 0:
        for bullet in my_bullet:
            if bullet.ycor() == INITIAL_BULLET_POSITION:
                bullet.goto(player.xcor(), player.ycor())
                break
    move_bullet(my_bullet)
    reset_bullet(my_bullet)



if not is_winning:
    scoreboard.lose()
else:
    scoreboard.win()

screen.mainloop()
