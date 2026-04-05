import pygame
import random
pygame.init()

screen = pygame.display.set_mode((800, 600))
clock = pygame.time.Clock()

font = pygame.font.Font(None, 74)

player = pygame.Vector2(400, 500)
enemy = pygame.Vector2(400, 100)
platforma = pygame.Vector2(200, 400)

platform_speed = 200
platform_dir = 1
running = True
game_over = False
score = 0
image_loaded = pygame.image.load('img/nyan-cat_________₍⸍⸌̣ʷ̣̫⸍̣⸌₎ (1).png')
image = pygame.transform.scale(image_loaded, (100,100))
flipped_img = pygame.transform.flip(image, True, False)
image2 = image

image_loaded1 = pygame.image.load('img/Minecraft-Milk-Bucket-Pixel-Art-Item-Block-Sticker (1).png')
image1 = pygame.transform.scale(image_loaded1, (60, 60))


while running:
    dt = clock.tick(60) / 1000
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
    if not game_over:

        keys = pygame.key.get_pressed()
        if keys[pygame.K_a]:
            player.x -= 300 * dt
            image2 = flipped_img
        if keys[pygame.K_w]: player.y -= 300 * dt
        if keys[pygame.K_d]:
            player.x += 300 * dt
            image2 = image
        if keys[pygame.K_s]: player.y += 300 * dt

        platforma.x += platform_speed * platform_dir * dt

        if platforma.x <= 0:
            platforma.x = 0
            platform_dir *= -1
        if platforma.x >= 600:
            platforma.x = 600
            platform_dir *= -1
        player_rect = pygame.Rect(player.x - 20, player.y - 20, 40, 40)
        platform_rect = pygame.Rect(platforma.x, platforma.y, 200, 50)

        if player.distance_to(enemy) <= 40:
            score += 1
            enemy = pygame.Vector2(random.randint(1, 780), random.randint(1, 580))

        if player_rect.colliderect(platform_rect):
            game_over = True

    screen.fill((0, 0, 0))

    if not game_over:
        screen.blit(image2,(player.x - 50, player.y - 50))
        screen.blit(image1, (enemy.x - 30, enemy.y - 30))
        pygame.draw.rect(screen, "red", (platforma.x, platforma.y, 200, 50))

    else:
        text = font.render("GAME OVER", True, (255, 0, 0))
        score_text = font.render(f"Score: {score}", True, (255, 255, 255))

        screen.blit(text, (250, 200))
        screen.blit(score_text, (300, 300))

    pygame.display.flip()
