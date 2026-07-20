# Space Invaders Shooter

A classic-style space shooter where the player controls a spaceship against waves of alien invaders and three increasingly challenging bosses.

## How to Play

The player moves the mouse to control the spaceship — the ship follows the cursor's position on screen. The ship fires automatically at regular intervals. The player must avoid enemy bullets and direct collisions with enemies, or it's game over.

## Game Structure

The game is played across **3 boss encounters**, each preceded by a wave of basic alien enemies.

### Boss Mechanics

Every boss shares a few common rules:

- **Grace period:** each boss is briefly invulnerable and unable to attack at the start of its encounter. The player can use this time to prepare.
- **Unique health pools:** each boss has its own health total, and takes a different number of hits to defeat.
- **Damage feedback:** when a boss is successfully hit, its sprite flashes red to confirm the hit landed.

## Enemies & Bosses

### 1. Basic Alien Wave
Standard alien invaders that fire red bullets at the player. Avoid their bullets and direct contact. This is the easiest stage in the game, and it reappears between each boss encounter.

### 2. Giant UFO (Boss 1)
Player's first boss. Similar to the basic aliens, the UFO fires red bullets continuously. Its weak point is the center — aim there to deal damage.

### 3. Spaceship (Boss 2)
A tougher encounter. This boss launches smaller alien fighters at random, which **cannot be destroyed** by player bullets. Like the UFO, it only takes damage when hit in the center.

### 4. Dragon (Boss 3 — Final Boss)
The final and hardest challenge in the game. Its abilities are kept secret — player will have to discover themselves. Good luck, and congratulations on making it this far.