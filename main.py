import pygame
import sys

pygame.init()

# -----------------------------
# 화면 설정
# -----------------------------
WIDTH, HEIGHT = 500, 700
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Rhythm Game")

clock = pygame.time.Clock()

# -----------------------------
# 색상
# -----------------------------
BLACK = (20, 20, 20)
WHITE = (255, 255, 255)
RED = (255, 100, 100)
GRAY = (80, 80, 80)
GREEN = (100, 255, 100)

font = pygame.font.SysFont(None, 36)
big_font = pygame.font.SysFont(None, 50)

# -----------------------------
# 레인 설정
# -----------------------------
lane_x = [50, 160, 270, 380]
lane_width = 70

keys = {
    pygame.K_d: 0,
    pygame.K_f: 1,
    pygame.K_j: 2,
    pygame.K_k: 3,
}

# -----------------------------
# 노트 데이터
# (시간(ms), 레인)
# -----------------------------
notes = [
    [1000, 0],
    [1500, 1],
    [2000, 2],
    [2500, 3],
    [3000, 0],
    [3500, 2],
    [4000, 1],
    [4500, 3],
    [5000, 0],
    [5500, 1],
    [6000, 2],
    [6500, 3],
]

note_speed = 350
hit_line_y = 600

score = 0
combo = 0
judge_text = ""

start_time = pygame.time.get_ticks()

running = True

while running:

    current_time = pygame.time.get_ticks() - start_time

    screen.fill(BLACK)

    # -------------------------
    # 이벤트
    # -------------------------
    for event in pygame.event.get():

        if event.type == pygame.QUIT:
            running = False

        if event.type == pygame.KEYDOWN:

            if event.key in keys:

                lane = keys[event.key]

                hit = False

                for note in notes[:]:

                    note_time, note_lane = note

                    if lane != note_lane:
                        continue

                    diff = abs(current_time - note_time)

                    if diff <= 50:
                        judge_text = "PERFECT"
                        score += 300
                        combo += 1
                        notes.remove(note)
                        hit = True
                        break

                    elif diff <= 100:
                        judge_text = "GREAT"
                        score += 200
                        combo += 1
                        notes.remove(note)
                        hit = True
                        break

                    elif diff <= 150:
                        judge_text = "GOOD"
                        score += 100
                        combo += 1
                        notes.remove(note)
                        hit = True
                        break

                if not hit:
                    judge_text = "MISS"
                    combo = 0

    # -------------------------
    # Miss 처리
    # -------------------------
    for note in notes[:]:

        note_time, lane = note

        if current_time - note_time > 150:
            notes.remove(note)
            combo = 0

    # -------------------------
    # 레인 그리기
    # -------------------------
    for x in lane_x:
        pygame.draw.rect(screen, GRAY, (x, 0, lane_width, HEIGHT), 1)

    # -------------------------
    # 노트 그리기
    # -------------------------
    for note_time, lane in notes:

        time_diff = (note_time - current_time) / 1000

        y = hit_line_y - time_diff * note_speed

        if -30 < y < HEIGHT:
            pygame.draw.rect(
                screen,
                RED,
                (lane_x[lane], y, lane_width, 20)
            )

    # -------------------------
    # 판정선
    # -------------------------
    pygame.draw.line(
        screen,
        GREEN,
        (0, hit_line_y),
        (WIDTH, hit_line_y),
        4
    )

    # -------------------------
    # 텍스트
    # -------------------------
    score_text = font.render(f"Score : {score}", True, WHITE)
    combo_text = font.render(f"Combo : {combo}", True, WHITE)
    judge = big_font.render(judge_text, True, WHITE)

    screen.blit(score_text, (20, 20))
    screen.blit(combo_text, (20, 60))
    screen.blit(judge, (170, 120))

    pygame.display.flip()
    clock.tick(60)

pygame.quit()
sys.exit()
