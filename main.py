import pygame
import sys

pygame.init()

# 화면 설정
WIDTH, HEIGHT = 400, 600
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Mini Rhythm Game")

clock = pygame.time.Clock()

# 색상
WHITE = (255, 255, 255)
RED = (255, 100, 100)

# 노트 설정
notes = [1000, 2000, 3000, 4000]  # ms (노트 등장 시간)
note_speed = 300  # px/sec
hit_line_y = 500

# 점수
score = 0

# 시작 시간
start_time = pygame.time.get_ticks()

running = True
while running:
    dt = clock.tick(60) / 1000  # 초 단위
    current_time = pygame.time.get_ticks() - start_time

    screen.fill((0, 0, 0))

    # 이벤트 처리
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_SPACE:
                # 가장 가까운 노트 찾기
                for note_time in notes:
                    diff = abs(current_time - note_time)

                    if diff < 300:  # 판정 범위
                        score += 1
                        notes.remove(note_time)
                        print("HIT!", score)
                        break

    # 노트 그리기
    for note_time in notes:
        time_diff = (note_time - current_time) / 1000  # 초
        y = hit_line_y - (time_diff * note_speed)

        if 0 < y < HEIGHT:
            pygame.draw.rect(screen, RED, (180, y, 40, 20))

    # 판정선
    pygame.draw.line(screen, WHITE, (0, hit_line_y), (WIDTH, hit_line_y), 2)

    pygame.display.flip()

pygame.quit()
sys.exit()
