
import pygame
import sys

pygame.init()

WIDTH = 800
HEIGHT = 600

screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("PyRogue")

# Player settings
player_x = 400
player_y = 300
player_size = 40
player_speed = 5

# Enemy settings
enemy_x = 600
enemy_y = 300
enemy_size = 40
enemy_speed = 2

# Tile settings
TILE_SIZE = 40

# Wall settings
WALL_COLOR = (100, 100, 120)

clock = pygame.time.Clock()
font = pygame.font.Font(None, 36)

# Score and health
score = 0
health = 100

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

running = True

while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    # Player movement
    keys = pygame.key.get_pressed()

    new_x = player_x
    new_y = player_y

    if keys[pygame.K_LEFT]:
        new_x -= player_speed
    if keys[pygame.K_RIGHT]:
        new_x += player_speed
    if keys[pygame.K_UP]:
        new_y -= player_speed
    if keys[pygame.K_DOWN]:
        new_y += player_speed

    # Create player rectangle
    player_rect = pygame.Rect(
        new_x, new_y, player_size, player_size
    )

    # Check wall collision
    if not any(player_rect.colliderect(wall) for wall in wall_rects):
        player_x = new_x
        player_y = new_y

    # Collect coins
    player_rect = pygame.Rect(
    player_x, player_y, player_size, player_size
    )

    collected_coins = [
    coin for coin in coins
    if player_rect.colliderect(coin)
    ]

    score += len(collected_coins)

    coins = [
      coin for coin in coins
      if not player_rect.colliderect(coin)
  ]
    # Enemy AI - chase the player
    if enemy_x < player_x:
       enemy_x += enemy_speed
    elif enemy_x > player_x:
       enemy_x -= enemy_speed

    if enemy_y < player_y:
       enemy_y += enemy_speed
    elif enemy_y > player_y:
       enemy_y -= enemy_speed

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

    # Draw dungeon walls
    for wall in wall_rects:
        pygame.draw.rect(screen, WALL_COLOR, wall)

    # Draw coins
    for coin in coins:
        pygame.draw.ellipse(screen, COIN_COLOR, coin)

    # Draw score
    score_text = font.render(f"Score: {score}", True, (255, 255, 255))
    screen.blit(score_text, (10, 10))

    health_text = font.render(
    f"Health: {health}",
    True,
    (255, 80, 80)
    ) 
    screen.blit(health_text, (10, 45))

    # Draw enemy
    pygame.draw.rect(
        screen,
        (220, 50, 50),
        (enemy_x, enemy_y, enemy_size, enemy_size)
    ) 

    # Draw player
    pygame.draw.rect(
        screen,
        (50, 200, 100),
        (player_x, player_y, player_size, player_size)
    )

    pygame.display.flip()
    clock.tick(60)

pygame.quit()
sys.exit()
