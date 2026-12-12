import random
import math
import pygame

pygame.init()
screen = pygame.display.set_mode((800, 600))
pygame.display.set_caption("Padający śnieg")
clock = pygame.time.Clock()
font = pygame.font.SysFont(None, 36)

snowflakes = []
spawn_timer = 0.0
spawn_interval = 1.0  # nowy płatek co 1 sekundę (możesz przyspieszać w miarę gry)
score = 0
game_over = False

def spawn_snowflake():
    r = random.randint(14, 24)
    x = random.randint(r + 10, screen.get_width() - r - 10)
    y = -r
    speed = random.uniform(90.0, 170.0)
    snowflakes.append({"x": x, "y": float(y), "r": r, "speed": speed})

# Pierwszy płatek na start
spawn_snowflake()

running = True
while running:
    dt = clock.tick(60) / 1000.0

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

        if not game_over and event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
            mx, my = event.pos
            # Iterujemy od końca listy, żeby bezpiecznie usuwać elementy
            for i in range(len(snowflakes) - 1, -1, -1):
                flake = snowflakes[i]
                dist = math.hypot(mx - flake["x"], my - flake["y"])
                # Dodajemy +6 px tolerancji na kliknięcie
                if dist <= flake["r"] + 6:
                    snowflakes.pop(i)
                    score += 1
                    # Lekkie przyspieszenie pojawiania się płatków
                    spawn_interval = max(0.3, spawn_interval * 0.97)
                    break

    if not game_over:
        spawn_timer += dt
        if spawn_timer >= spawn_interval:
            spawn_timer = 0.0
            spawn_snowflake()

        for flake in snowflakes:
            flake["y"] += flake["speed"] * dt
            if flake["y"] + flake["r"] >= screen.get_height():
                game_over = True
                break

    screen.fill((20, 28, 46))

    for flake in snowflakes:
        cx, cy, r = int(flake["x"]), int(flake["y"]), flake["r"]
        pygame.draw.circle(screen, (235, 245, 255), (cx, cy), r)
        # Proste ramiona płatka śniegu dla czytelniejszego wyglądu
        pygame.draw.line(screen, (170, 205, 235), (cx - r, cy), (cx + r, cy), 2)
        pygame.draw.line(screen, (170, 205, 235), (cx, cy - r), (cx, cy + r), 2)

    score_surf = font.render(f"Punkty: {score}", True, (255, 255, 255))
    screen.blit(score_surf, (16, 14))

    if game_over:
        over_surf = font.render(f"Koniec gry! Wynik: {score}", True, (255, 110, 110))
        rect = over_surf.get_rect(center=(screen.get_width() // 2, screen.get_height() // 2))
        screen.blit(over_surf, rect)

    pygame.display.flip()

pygame.quit()