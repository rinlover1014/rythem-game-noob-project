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

#레인 위치
notes = [
    (1000, 0),
    (1500, 1),
    (2000, 2),
    (2500, 3),
]
lane_x = [40, 130, 220, 310]

#입력 키
keys = {
    pygame.K_d: 0,
    pygame.K_f: 1,
    pygame.K_j: 2,
    pygame.K_k: 3,
}

#레인 모형
for note_time, lane in notes:
    time_diff = (note_time - current_time) / 1000
    y = hit_line_y - time_diff * note_speed
    pygame.draw.rect(screen, RED, (lane_x[lane], y, 40, 20))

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

    #판정
    diff = abs(current_time - note_time)
if diff <= 50:
    print("PERFECT")
elif diff <= 100:
    print("GREAT")
elif diff <= 200:
    print("GOOD")
elif diff <= 300:
    print("BAD")
else:
    continue

    git fetch origin
git switch judgment
    
    pygame.display.flip()

pygame.quit()
sys.exit()
