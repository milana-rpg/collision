import pygame
import random

pygame.init()

screen = pygame.display.set_mode((800, 600))
background = pygame.image.load('img/Space-Pixel-Art_1.png')
background = pygame.transform.scale(background, (800, 600))
clock = pygame.time.Clock()

font = pygame.font.Font(None, 74)

class Player:
    def __init__(self):
        self.pos = pygame.Vector2(400, 500)

        self.image_loaded = pygame.image.load('img/photo_2026-04-05_15-18-52.png')
        self.image = pygame.transform.scale(self.image_loaded, (100, 100))

        self.image_loaded1 = pygame.image.load('img/qwertyuiop[oiuygfv.png')
        self.image1 = pygame.transform.scale(self.image_loaded1, (100, 100))

        self.anim = [self.image, self.image1]

        self.animation_timer = 0
        self.anim_frame_speed = 1.0
        self.frame = 0

    def otrazheniye (self):
        self.flipped_img = [pygame.transform.flip(img, True, False) for img in self.anim]
        self.otrazheniyi = self.anim

    def collision(self):
        return pygame.Rect(self.pos.x - 50, self.pos.y - 50, 100, 100)

    def update(self, dt):
        keys = pygame.key.get_pressed()
        if keys[pygame.K_a]:
            self.pos.x -= 300 * dt
            self.current_anim = self.flipped_img
        if keys[pygame.K_w]: self.pos.y -= 300 * dt
        if keys[pygame.K_d]:
            self.pos.x += 300 * dt
            self.otrazheniyi = self.anim
        if keys[pygame.K_s]: self.pos.y += 300 * dt

    def draw(self, screen, dt):
        frame = self.get_animation_frame(dt)
        blit_pos = (self.pos.x - frame.get_width() // 2, self.pos.y - frame.get_height() // 2)
        screen.blit(frame, blit_pos)

    def get_animation_frame(self, dt):
            self.animation_timer += dt
            if self.animation_timer >= self.anim_frame_speed:
                self.frame += 1
                if self.frame == len(self.anim):
                    self.frame = 0
                self.animation_timer = 0
            return self.anim[self.frame]


class Enemy:
    def __init__(self):
        image_loaded2 = pygame.image.load('img/Minecraft-Milk-Bucket-Pixel-Art-Item-Block-Sticker (1).png')
        self.image2 = pygame.transform.scale(image_loaded2, (60, 60))
        self.enemy_pos = pygame.Vector2(400, 100)

    def respawn(self):
        self.enemy_pos = pygame.Vector2(random.randint(30, 770), random.randint(30, 570))

    def collision(self):
        return pygame.Rect(self.enemy_pos.x - 30, self.enemy_pos.y - 30, 60, 60)

    def draw(self, screen):
        screen.blit(self.image2, (self.enemy_pos.x - 30, self.enemy_pos.y - 30))


class Platform:
    def __init__(self):
        self.platform_pos = pygame.Vector2(200, 400)
        self.platform_speed = 200
        self.platform_dir = 1

    def update(self, dt):
        self.platform_pos.x += self.platform_speed * self.platform_dir * dt
        if self.platform_pos.x <= 0:
            self.platform_pos.x = 0
            self.platform_dir *= -1
        if self.platform_pos.x >= 600:
            self.platform_pos.x = 600
            self.platform_dir *= -1

    def collision (self):
        return pygame.Rect(self.platform_pos.x, self.platform_pos.y, 200, 50)

    def draw(self, screen):
        pygame.draw.rect(screen, "grey", (self.platform_pos.x, self.platform_pos.y, 200, 50))

class Rock:
    def __init__(self):
        rock_img_loaded = pygame.image.load('img/Без-названия (1).png')
        self.rock_img = pygame.transform.scale(rock_img_loaded, (50, 50))

    def hz_kak_nazvat (self):
        self.rect = pygame.Rect(
            random.randint(0, 750),
            random.randint(0, 550),
            40,
            40
        )

    def draw(self, screen):
        screen.blit(self.rock_img, (self.rect.x, self.rect.y))


player = Player()
player.otrazheniye()
enemy = Enemy()
platform = Platform()
rock = Rock()
rocks = [Rock() for _ in range(5)]
for r in rocks:
    r.hz_kak_nazvat()

running = True
game_over = False
score = 0

while running:
    dt = clock.tick(60) / 1000
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    if not game_over:
        player.update(dt)
        platform.update(dt)

        if player.collision().colliderect(enemy.collision()):
            score += 1
            enemy.respawn()

        if player.collision().colliderect(platform.collision()):
            game_over = True

        # for rock in rocks:
        #     if player.collision().colliderect(rock.hz_kak_nazvat()):
        #         game_over = True

    screen.fill((0, 0, 0))

    if not game_over:
        screen.blit(background, (0, 0))

        player.draw(screen, dt)
        enemy.draw(screen)
        platform.draw(screen)

        for rock in rocks:
            rock.draw(screen)

    else:
        text = font.render("GAME OVER", True, (255, 0, 0))
        score_text = font.render(f"Score: {score}", True, (255, 255, 255))

        screen.blit(text, (250, 200))
        screen.blit(score_text, (300, 300))

    pygame.display.flip()
