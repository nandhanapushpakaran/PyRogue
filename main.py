
import pygame
import sys

pygame.init()

WIDTH = 800
HEIGHT = 600

screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("PyRogue")


# Player class
class Player:
    def __init__(self):
        self.x = 400
        self.y = 300
        self.size = 40
        self.speed = 5
        self.color = (50, 200, 100)

    def get_rect(self):
        return pygame.Rect(
            self.x, self.y, self.size, self.size
        )

    def move(self, keys, walls):
        new_x = self.x
        new_y = self.y

        if keys[pygame.K_LEFT]:
            new_x -= self.speed
        if keys[pygame.K_RIGHT]:
            new_x += self.speed
        if keys[pygame.K_UP]:
            new_y -= self.speed
        if keys[pygame.K_DOWN]:
            new_y += self.speed

        new_rect = pygame.Rect(
            new_x, new_y, self.size, self.size
        )

        if not any(new_rect.colliderect(wall) for wall in walls):
            self.x = new_x
            self.y = new_y

    def draw(self, screen):
        pygame.draw.rect(screen, self.color, self.get_rect())


# Enemy class
class Enemy:
    def __init__(self):
        self.x = 600
        self.y = 300
        self.size = 40
        self.speed = 2
        self.color = (220, 50, 50)

    def get_rect(self):
        return pygame.Rect(
            self.x, self.y, self.size, self.size
        )

    def move_towards_player(self, player, offset_x=0, offset_y=0, walls=None):
       target_x = player.x + offset_x
       target_y = player.y + offset_y

       old_x = self.x
       old_y = self.y

       if self.x < target_x:
         self.x += self.speed
       elif self.x > target_x:
         self.x -= self.speed

       if not any(self.get_rect().colliderect(wall) for wall in walls or []):
            pass
       else:
            self.x = old_x

       if self.y < target_y:
           self.y += self.speed
       elif self.y > target_y:
           self.y -= self.speed

       if any(self.get_rect().colliderect(wall) for wall in walls or []):
          self.x = old_x
          self.y = old_y

    def draw(self, screen):
        pygame.draw.rect(
            screen,
            self.color,
            self.get_rect()
        )

# Enemy settings
enemies = [
    Enemy(),
    Enemy(),
    Enemy()
]

# Give each enemy a different starting position
enemies[0].x = 600
enemies[0].y = 300

enemies[1].x = 200
enemies[1].y = 100

enemies[2].x = 600
enemies[2].y = 450

enemy_health = [30, 30, 30]
attack_damage = 10

# Tile settings
TILE_SIZE = 40

# Wall settings
WALL_COLOR = (100, 100, 120)

clock = pygame.time.Clock()
player = Player()
font = pygame.font.Font(None, 36)

# Score and health
score = 0
health = 100
game_won = False

# Enemy damage settings
enemy_damage = 10
damage_cooldown = 1000  # milliseconds
last_damage_time = 0

# Create dungeon walls
wall_rects = []

for x in range(0, WIDTH, TILE_SIZE):
    wall_rects.append(pygame.Rect(x, 0, TILE_SIZE, TILE_SIZE))
    wall_rects.append(pygame.Rect(x, HEIGHT - TILE_SIZE, TILE_SIZE, TILE_SIZE))

for y in range(0, HEIGHT, TILE_SIZE):
    wall_rects.append(pygame.Rect(0, y, TILE_SIZE, TILE_SIZE))
    wall_rects.append(pygame.Rect(WIDTH - TILE_SIZE, y, TILE_SIZE, TILE_SIZE))

# Add internal dungeon obstacles
# Coin settings
COIN_COLOR = (255, 215, 0)

coins = [
    pygame.Rect(120, 120, 20, 20),
    pygame.Rect(400, 160, 20, 20),
    pygame.Rect(600, 240, 20, 20),
    pygame.Rect(160, 400, 20, 20),
]
wall_rects.append(pygame.Rect(200, 200, 160, 40))
wall_rects.append(pygame.Rect(480, 320, 40, 120))
wall_rects.append(pygame.Rect(280, 440, 120, 40))

def reset_game():
    global player, enemies, enemy_health
    global coins, score, health, game_won
    global last_damage_time

    # Reset player
    player = Player()

    # Reset enemies
    enemies = [Enemy(), Enemy(), Enemy()]

    enemies[0].x, enemies[0].y = 600, 300
    enemies[1].x, enemies[1].y = 200, 100
    enemies[2].x, enemies[2].y = 600, 450

    enemy_health = [30, 30, 30]

    # Restore coins
    coins = [
        pygame.Rect(120, 120, 20, 20),
        pygame.Rect(400, 160, 20, 20),
        pygame.Rect(600, 240, 20, 20),
        pygame.Rect(160, 400, 20, 20),
    ]

    # Reset score and health
    score = 0
    health = 100
    game_won = False

    last_damage_time = 0


running = True


running = True

while running:
    space_pressed = False

    # Handle events
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_SPACE:
                space_pressed = True

            if event.key == pygame.K_r:
                if game_won or health <= 0:
                    reset_game()

    # Only run gameplay when the game is active
    if not game_won and health > 0:

        # Player movement
        keys = pygame.key.get_pressed()
        player.move(keys, wall_rects)

        # Player attack
        if space_pressed:
            for i, enemy in enumerate(enemies):
                if enemy_health[i] > 0:
                    if player.get_rect().colliderect(enemy.get_rect()):
                        enemy_health[i] = max(
                            0, enemy_health[i] - attack_damage
                        )
                        print(f"Enemy {i + 1} health: {enemy_health[i]}")
                        break

        # Collect coins
        player_rect = player.get_rect()

        collected_coins = [
            coin for coin in coins
            if player_rect.colliderect(coin)
        ]

        score += len(collected_coins)

        coins = [
            coin for coin in coins
            if not player_rect.colliderect(coin)
        ]

        # Check victory
        if len(coins) == 0:
            game_won = True

        # Enemy AI
        enemy_offsets = [
            (-60, 0),
            (60, 0),
            (0, -60)
        ]

        if not game_won:
            for i, enemy in enumerate(enemies):
                if enemy_health[i] > 0:
                    offset_x, offset_y = enemy_offsets[i]
                    enemy.move_towards_player(
                        player, offset_x, offset_y, wall_rects
                    )

        # Enemy collision and player damage
        if not game_won:
            current_time = pygame.time.get_ticks()

            for i, enemy in enumerate(enemies):
                if enemy_health[i] > 0:
                    if player.get_rect().colliderect(enemy.get_rect()):
                        if current_time - last_damage_time >= damage_cooldown:
                            health -= enemy_damage
                            last_damage_time = current_time

    # Draw background
    screen.fill((25, 25, 35))

    # Draw grid
    for x in range(0, WIDTH, TILE_SIZE):
        for y in range(0, HEIGHT, TILE_SIZE):
            pygame.draw.rect(
                screen,
                (45, 45, 60),
                (x, y, TILE_SIZE, TILE_SIZE),
                1
            )

    # Draw walls
    for wall in wall_rects:
        pygame.draw.rect(screen, WALL_COLOR, wall)

    # Draw coins
    for coin in coins:
        pygame.draw.ellipse(screen, COIN_COLOR, coin)

    # Draw score
    score_text = font.render(
        f"Score: {score}", True, (255, 255, 255)
    )
    screen.blit(score_text, (10, 10))

    # Draw player health
    health_text = font.render(
        f"Health: {health}", True, (255, 80, 80)
    )
    screen.blit(health_text, (10, 45))

    # Draw enemies
    for i, enemy in enumerate(enemies):
        if enemy_health[i] > 0:
            enemy.draw(screen)

    # Draw player
    player.draw(screen)

    # Victory screen
    if game_won:
        win_font = pygame.font.Font(None, 80)
        win_text = win_font.render(
            "YOU WIN!", True, (0, 255, 0)
        )
        win_rect = win_text.get_rect(
            center=(WIDTH // 2, HEIGHT // 2 - 30)
        )
        screen.blit(win_text, win_rect)

        restart_text = font.render(
            "Press R to restart", True, (255, 255, 255)
        )
        restart_rect = restart_text.get_rect(
            center=(WIDTH // 2, HEIGHT // 2 + 40)
        )
        screen.blit(restart_text, restart_rect)

    # Game over screen
    elif health <= 0:
        game_over_text = font.render(
            "GAME OVER!", True, (255, 50, 50)
        )
        restart_text = font.render(
            "Press R to restart", True, (255, 255, 255)
        )

        screen.blit(
            game_over_text,
            (WIDTH // 2 - 100, HEIGHT // 2 - 30)
        )
        screen.blit(
            restart_text,
            (WIDTH // 2 - 110, HEIGHT // 2 + 20)
        )

    # All enemies defeated
    if (
        all(hp <= 0 for hp in enemy_health)
        and len(coins) > 0
        and not game_won
        and health > 0
   ):
        defeated_text = font.render(
          "ALL ENEMIES DEFEATED!",
           True,
           (255, 255, 0)
       )
        screen.blit(
          defeated_text,
          (WIDTH // 2 - 170, HEIGHT // 2 - 50)
       )

    # Update display
    pygame.display.flip()
    clock.tick(60)

pygame.quit()
sys.exit()
