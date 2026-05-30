"""
ĐỒ ÁN PYTHON - BRICK BREAKER
Họ tên: Lã Minh Đức
Lớp: TH30.04
Mã sinh viên: 3025128976
Ngày hoàn thành: 30/05/2026
"""
import pygame
import sys

pygame.init()

# ====================== CÀI ĐẶT ======================
WIDTH, HEIGHT = 800, 600
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Brick Breaker - Đồ Án Python")

# Màu sắc
BLACK = (0, 0, 0)
WHITE = (255, 255, 255)
RED = (255, 60, 60)
BLUE = (60, 160, 255)
YELLOW = (255, 220, 0)
GREEN = (60, 255, 60)
PURPLE = (180, 60, 255)
DARK_BLUE = (10, 20, 50)

# Font chữ
title_font = pygame.font.SysFont(None, 75)
font = pygame.font.SysFont(None, 40)
small_font = pygame.font.SysFont(None, 24)

clock = pygame.time.Clock()
FPS = 60

# ====================== BIẾN GAME ======================
paddle_width = 100
paddle_height = 15
paddle_speed = 8
ball_radius = 12

game_state = "MAIN_MENU"  # MAIN_MENU, LEVEL_SELECT, PLAYING, PAUSED, GAME_OVER
current_level = 1
score = 0
lives = 3

paddle_x = WIDTH // 2 - paddle_width // 2
paddle_y = HEIGHT - 40

bricks = []
ball_x = ball_y = ball_speed_x = ball_speed_y = 0
ball_ready = True


# ====================== HÀM HỖ TRỢ ======================

def reset_ball():
    global ball_x, ball_y, ball_speed_x, ball_speed_y, ball_ready
    ball_x = paddle_x + paddle_width // 2
    ball_y = paddle_y - ball_radius - 5
    ball_speed_x = 0
    ball_speed_y = 0
    ball_ready = True


def get_ball_speed(level):
    speeds = {1: 7.0, 2: 7.8, 3: 8.5}
    return speeds.get(level, 7.0)


def get_paddle_width(level):
    widths = {1: 100, 2: 90, 3: 80}
    return widths.get(level, 100)


def create_level_layout(level):
    global bricks, paddle_width
    bricks = []
    paddle_width = get_paddle_width(level)

    if level == 1:  # Hình chữ nhật
        for row in range(5):
            for col in range(8):
                bricks.append([col * 85 + 45, row * 35 + 70, True])
    elif level == 2:  # Kim tự tháp
        for row in range(6):
            bricks_in_row = 8 - row * 2
            start_col = (8 - bricks_in_row) // 2
            for col in range(bricks_in_row):
                bricks.append([(start_col + col) * 85 + 45, row * 35 + 70, True])
    elif level == 3:  # Bố trí caro
        for row in range(7):
            for col in range(8):
                if (row + col) % 2 == 0:
                    bricks.append([col * 85 + 45, row * 35 + 60, True])


def start_level(level):
    global current_level, score, lives, paddle_width
    current_level = level
    score = 0
    lives = 3
    create_level_layout(level)
    reset_ball()


def draw_background():
    screen.fill(DARK_BLUE)
    for i in range(60):
        x = (i * 37) % WIDTH
        y = (i * 23) % (HEIGHT - 100)
        pygame.draw.circle(screen, WHITE, (x, y), 1)


def draw_lives():
    for i in range(lives):
        x = WIDTH - 60 - i * 35
        pygame.draw.circle(screen, RED, (x, 25), 9)
        pygame.draw.circle(screen, RED, (x + 13, 25), 9)
        pygame.draw.polygon(screen, RED, [(x - 7, 29), (x + 20, 29), (x + 6, 48)])


def draw_bricks():
    colors = [RED, YELLOW, PURPLE]
    color = colors[current_level - 1]
    for brick in bricks:
        if brick[2]:
            pygame.draw.rect(screen, color, (brick[0], brick[1], 70, 25))
            pygame.draw.rect(screen, WHITE, (brick[0], brick[1], 70, 25), 2)


def check_collisions():
    global ball_speed_x, ball_speed_y, score, lives, game_state

    # Va chạm tường
    if ball_x - ball_radius <= 0 or ball_x + ball_radius >= WIDTH:
        ball_speed_x *= -1
    if ball_y - ball_radius <= 0:
        ball_speed_y *= -1

    # Va chạm paddle
    if (paddle_y <= ball_y + ball_radius <= paddle_y + paddle_height and
            paddle_x <= ball_x <= paddle_x + paddle_width):
        ball_speed_y *= -1
        hit_pos = (ball_x - (paddle_x + paddle_width / 2)) / (paddle_width / 2)
        ball_speed_x += hit_pos * 3.5

    # Va chạm gạch
    for brick in bricks:
        if brick[2]:
            bx, by, _ = brick
            if bx <= ball_x <= bx + 70 and by <= ball_y <= by + 25:
                brick[2] = False
                ball_speed_y *= -1
                score += 10
                break

    # Rơi xuống
    if ball_y > HEIGHT:
        lives -= 1
        if lives <= 0:
            game_state = "GAME_OVER"
        else:
            reset_ball()


def level_complete():
    return all(not brick[2] for brick in bricks)


# ====================== VÒNG LẶP CHÍNH ======================
while True:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            sys.exit()

        # MENU
        if game_state == "MAIN_MENU":
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_SPACE:
                    game_state = "LEVEL_SELECT"
                elif event.key == pygame.K_q:
                    pygame.quit()
                    sys.exit()

        # CHỌN LEVEL
        elif game_state == "LEVEL_SELECT":
            if event.type == pygame.KEYDOWN:
                if event.key in (pygame.K_1, pygame.K_KP1):
                    start_level(1)
                    game_state = "PLAYING"
                elif event.key in (pygame.K_2, pygame.K_KP2):
                    start_level(2)
                    game_state = "PLAYING"
                elif event.key in (pygame.K_3, pygame.K_KP3):
                    start_level(3)
                    game_state = "PLAYING"
                elif event.key == pygame.K_ESCAPE:
                    game_state = "MAIN_MENU"

        # ĐANG CHƠI
        elif game_state == "PLAYING":
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_p:
                    game_state = "PAUSED"
                elif ball_ready:
                    speed = get_ball_speed(current_level)
                    if event.key == pygame.K_SPACE:
                        ball_speed_x = 0
                        ball_speed_y = -speed
                        ball_ready = False
                    elif event.key == pygame.K_q:
                        ball_speed_x = -5
                        ball_speed_y = -speed
                        ball_ready = False
                    elif event.key == pygame.K_e:
                        ball_speed_x = 5
                        ball_speed_y = -speed
                        ball_ready = False

        # PAUSE & GAME OVER
        elif game_state in ("PAUSED", "GAME_OVER"):
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_r:
                    game_state = "MAIN_MENU"
                elif event.key == pygame.K_p and game_state == "PAUSED":
                    game_state = "PLAYING"

    # Logic chơi game
    if game_state == "PLAYING":
        keys = pygame.key.get_pressed()
        if keys[pygame.K_LEFT] or keys[pygame.K_a]:
            paddle_x -= paddle_speed
        if keys[pygame.K_RIGHT] or keys[pygame.K_d]:
            paddle_x += paddle_speed
        paddle_x = max(0, min(WIDTH - paddle_width, paddle_x))

        if not ball_ready:
            ball_x += ball_speed_x
            ball_y += ball_speed_y
            check_collisions()

        if level_complete():
            current_level += 1
            if current_level > 3:
                game_state = "GAME_OVER"
            else:
                start_level(current_level)
                ball_ready = True

    # ====================== VẼ MÀN HÌNH ======================
    draw_background()

    if game_state == "MAIN_MENU":
        title = title_font.render("BRICK BREAKER", True, YELLOW)
        start = font.render("Press SPACE to Select Level", True, WHITE)
        quit_text = small_font.render("Press Q to Quit", True, WHITE)
        screen.blit(title, (WIDTH // 2 - title.get_width() // 2, 150))
        screen.blit(start, (WIDTH // 2 - start.get_width() // 2, 300))
        screen.blit(quit_text, (WIDTH // 2 - quit_text.get_width() // 2, 400))

    elif game_state == "LEVEL_SELECT":
        title = title_font.render("SELECT LEVEL", True, YELLOW)
        screen.blit(title, (WIDTH // 2 - title.get_width() // 2, 120))
        for i in range(1, 4):
            color = GREEN if i == current_level else WHITE
            level_text = font.render(f"Level {i}   -   Press {i}", True, color)
            screen.blit(level_text, (WIDTH // 2 - level_text.get_width() // 2, 230 + i * 70))
        back = small_font.render("Press ESC to go back", True, WHITE)
        screen.blit(back, (WIDTH // 2 - back.get_width() // 2, 480))

    elif game_state == "PLAYING":
        draw_bricks()
        pygame.draw.rect(screen, BLUE, (paddle_x, paddle_y, paddle_width, paddle_height))
        pygame.draw.circle(screen, WHITE, (int(ball_x), int(ball_y)), ball_radius)

        score_text = font.render(f"Score: {score}", True, WHITE)
        level_text = font.render(f"Level: {current_level}", True, YELLOW)
        screen.blit(score_text, (20, 10))
        screen.blit(level_text, (WIDTH // 2 - level_text.get_width() // 2, 10))
        draw_lives()

        if ball_ready:
            guide = small_font.render("Q = Left    SPACE = Straight    E = Right", True, YELLOW)
            screen.blit(guide, (WIDTH // 2 - guide.get_width() // 2, paddle_y - 60))

        pause_info = small_font.render("P = Pause", True, YELLOW)
        screen.blit(pause_info, (WIDTH // 2 - pause_info.get_width() // 2, HEIGHT - 35))

    elif game_state == "PAUSED":
        draw_bricks()
        pygame.draw.rect(screen, BLUE, (paddle_x, paddle_y, paddle_width, paddle_height))
        pygame.draw.circle(screen, WHITE, (int(ball_x), int(ball_y)), ball_radius)
        draw_lives()

        score_text = font.render(f"Score: {score}", True, WHITE)
        level_text = font.render(f"Level: {current_level}", True, YELLOW)
        screen.blit(score_text, (20, 10))
        screen.blit(level_text, (WIDTH // 2 - level_text.get_width() // 2, 10))

        overlay = pygame.Surface((WIDTH, HEIGHT))
        overlay.set_alpha(180)
        overlay.fill(BLACK)
        screen.blit(overlay, (0, 0))

        pause_text = title_font.render("PAUSED", True, YELLOW)
        resume_text = font.render("P = Resume Game", True, WHITE)
        menu_text = font.render("R = Return to Main Menu", True, WHITE)
        screen.blit(pause_text, (WIDTH // 2 - pause_text.get_width() // 2, HEIGHT // 2 - 100))
        screen.blit(resume_text, (WIDTH // 2 - resume_text.get_width() // 2, HEIGHT // 2 - 20))
        screen.blit(menu_text, (WIDTH // 2 - menu_text.get_width() // 2, HEIGHT // 2 + 30))

    elif game_state == "GAME_OVER":
        draw_bricks()
        pygame.draw.rect(screen, BLUE, (paddle_x, paddle_y, paddle_width, paddle_height))
        pygame.draw.circle(screen, WHITE, (int(ball_x), int(ball_y)), ball_radius)
        draw_lives()

        overlay = pygame.Surface((WIDTH, HEIGHT))
        overlay.set_alpha(200)
        overlay.fill(BLACK)
        screen.blit(overlay, (0, 0))

        result = title_font.render("GAME OVER", True, RED)
        restart_text = small_font.render("Press R to Return to Main Menu", True, WHITE)
        screen.blit(result, (WIDTH // 2 - result.get_width() // 2, HEIGHT // 2 - 80))
        screen.blit(restart_text, (WIDTH // 2 - restart_text.get_width() // 2, HEIGHT // 2 + 20))

    pygame.display.flip()
    clock.tick(FPS)