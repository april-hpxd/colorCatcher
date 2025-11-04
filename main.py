import pygame, random, sys

pygame.init()

# --- Window setup ---
WIDTH, HEIGHT = 600, 800
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("🌈 Color Catcher Deluxe")

# --- Load assets ---
background = pygame.image.load("assets/background.jpg")
background = pygame.transform.scale(background, (WIDTH, HEIGHT))

# Cute font (add your own font.ttf in assets)
font = pygame.font.Font("assets/font.ttf", 36)
big_font = pygame.font.Font("assets/font.ttf", 64)

# Sounds
catch_sound = pygame.mixer.Sound("assets/win_sound.wav")
wrong_sound = pygame.mixer.Sound("assets/lose_sound.wav")
pygame.mixer.music.load("assets/music.wav")
pygame.mixer.music.play(-1)  # Loop forever

# --- Colors ---
WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
RED = (231, 76, 60)
BLUE = (52, 152, 219)
GREEN = (46, 204, 113)
COLORS = [RED, BLUE, GREEN]

# --- Game Variables ---
clock = pygame.time.Clock()
score = 0
lives = 3
speed = 5
game_active = True

# --- Player setup ---
player_color = random.choice(COLORS)
player = pygame.Rect(WIDTH//2 - 40, HEIGHT - 100, 80, 40)

# --- Falling object setup ---
fall_color = random.choice(COLORS)
fall_rect = pygame.Rect(random.randint(50, WIDTH-50), -50, 40, 40)

# --- Restart function ---
def reset_game():
    global score, lives, speed, player_color, fall_color, fall_rect, game_active
    score = 0
    lives = 3
    speed = 5
    player_color = random.choice(COLORS)
    fall_color = random.choice(COLORS)
    fall_rect.topleft = (random.randint(50, WIDTH-50), -50)
    game_active = True

# --- Draw text helper ---
def draw_text(text, font, color, x, y, center=False):
    surface = font.render(text, True, color)
    rect = surface.get_rect()
    if center:
        rect.center = (x, y)
    else:
        rect.topleft = (x, y)
    screen.blit(surface, rect)

# --- Game loop ---
while True:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            sys.exit()
        # Restart on Space after Game Over
        if not game_active and event.type == pygame.KEYDOWN and event.key == pygame.K_SPACE:
            reset_game()

    screen.blit(background, (0, 0))

    if game_active:
        # --- Player movement ---
        keys = pygame.key.get_pressed()
        if keys[pygame.K_LEFT] and player.left > 0:
            player.move_ip(-8, 0)
        if keys[pygame.K_RIGHT] and player.right < WIDTH:
            player.move_ip(8, 0)

        # --- Falling object movement ---
        fall_rect.move_ip(0, speed)
        if fall_rect.top > HEIGHT:
            fall_rect.topleft = (random.randint(50, WIDTH-50), -50)
            fall_color = random.choice(COLORS)
            speed += 0.1  # Increase speed gradually

        # --- Collision detection ---
        if player.colliderect(fall_rect):
            if fall_color == player_color:
                score += 1
                catch_sound.play()
            else:
                lives -= 1
                wrong_sound.play()
            fall_rect.topleft = (random.randint(50, WIDTH-50), -50)
            fall_color = random.choice(COLORS)
            player_color = random.choice(COLORS)
            if lives <= 0:
                game_active = False

        # --- Draw elements ---
        pygame.draw.rect(screen, player_color, player, border_radius=10)
        pygame.draw.ellipse(screen, fall_color, fall_rect)

        # --- HUD ---
        draw_text(f"Score: {score}", font, BLACK, 20, 20)
        draw_text(f"Lives: {lives}", font, BLACK, 20, 60)

    else:
        # --- Game Over screen ---
        draw_text("GAME OVER 💔", big_font, (255, 105, 180), WIDTH // 2, HEIGHT // 2 - 80, center=True)
        draw_text(f"Final Score: {score}", font, BLACK, WIDTH // 2, HEIGHT // 2, center=True)
        draw_text("Press SPACE to Restart", font, (90, 90, 90), WIDTH // 2, HEIGHT // 2 + 80, center=True)

    pygame.display.flip()
    clock.tick(60)
