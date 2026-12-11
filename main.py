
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

    def move_towards_player(self, player):
        if self.x < player.x:
            self.x += self.speed
        elif self.x > player.x:
            self.x -= self.speed

        if self.y < player.y:
            self.y += self.speed
        elif self.y > player.y:
            self.y -= self.speed

    def draw(self, screen):
        pygame.draw.rect(
            screen,
            self.color,
            self.get_rect()
        )



# Enemy settings
enemy = Enemy()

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
    player.move(keys, wall_rects)

    # Get player collision rectangle
    player_rect = player.get_rect()

    # Collect coins
    player_rect = pygame.Rect(
    player.x, player.y, player.size, player.size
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
    enemy.move_towards_player(player)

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
    enemy.draw(screen)

    # Draw player
    player.draw(screen)

    pygame.display.flip()
    clock.tick(60)

pygame.quit()
sys.exit()
