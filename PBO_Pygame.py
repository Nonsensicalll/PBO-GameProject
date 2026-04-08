import pygame
import sys
import random
import os
os.chdir(os.path.dirname(os.path.abspath(__file__)))

pygame.init()

WIDTH = 500
HEIGHT = 600
clock = pygame.time.Clock()
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Game Project")

Bird_img = pygame.transform.scale(pygame.image.load("Bird.png").convert_alpha(), (25, 25))
Pipe_img = pygame.image.load("Pipe.png").convert_alpha()
Background_img = pygame.transform.scale(pygame.image.load("Backgroundnight.png").convert_alpha(), (WIDTH, HEIGHT))

colors = {
    "white": (255, 255, 255),
    "red": (255, 0, 0),
    "blue": (0, 0, 255),
    "green": (0, 255, 0),
    "yellow": (255, 255, 0),
    "black": (0, 0, 0),
    "purple": (128, 0, 128),
    "gray": (128, 128, 128)
}

class Character:
    def __init__(self, x, y, color):
        self.x = x
        self.y = y
        self.width = 25
        self.height = 25
        self.color = color
        self.velocity = 0.3
        
    def draw(self, surface):
        pygame.draw.rect(surface, self.color, (self.x, self.y, self.width, self.height))

    def get_rect(self):
        return pygame.Rect(self.x, self.y, self.width, self.height)
    
    def border(self):
        if self.y < -self.height:
            self.y = -self.height
        if self.y > HEIGHT:
            self.y = HEIGHT
    
class Player(Character):
    def move(self):
        self.velocity += 0.1
        self.y += self.velocity

    def draw(self, surface):
        surface.blit(Bird_img, (self.x, self.y))

class Obstacle(Character): 
    def __init__(self, x, y, height, color):
        super().__init__(x, y, color)
        self.width = 50
        self.height = height

    def draw(self, surface):
        p_scaled = pygame.transform.scale(Pipe_img, (self.width, self.height))
        if self.y == 0:
            p_scaled = pygame.transform.flip(p_scaled, False, True)
        surface.blit(p_scaled, (self.x, self.y))

    def move(self):
        self.x -= 2


player= Player(250, 290, colors["yellow"])

running = True
game_over = False
obstacles = []
spawn_timer = 0
score = 0

while running:
        
    screen.blit(Background_img, (0, 0))

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
                running = False

        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_SPACE:
                player.velocity = -3

        if event.type == pygame.MOUSEBUTTONDOWN and game_over:
            game_over = False
            score = 0
            player.y = 290
            player.velocity = 0
            obstacles.clear()
            spawn_timer = 0

    if not game_over:
        player.move()
        player.border()

        spawn_timer += 1
        if spawn_timer > 90:
            random_height = random.randint(150,400)
            gap = 150
            obstacles.append(Obstacle(WIDTH, 0, random_height, colors["green"]))
            bottom_y = random_height + gap
            bottom_height = HEIGHT - bottom_y + 50
            obstacles.append(Obstacle(WIDTH, bottom_y, bottom_height, colors["green"]))
            spawn_timer = 0

        for obs in obstacles[:]:
            obs.move()
            if player.get_rect().colliderect(obs.get_rect()):
                game_over = True
            if not hasattr(obs, 'scored') and obs.x + obs.width < player.x:
                score += 0.5
                obs.scored = True
            if obs.x<-50:
                obstacles.remove(obs)

    player.draw(screen)
    for obs in obstacles:
        obs.draw(screen)

    score_surf = pygame.font.SysFont("bauhaus 93", 20).render(f"Score: {int(score)}", True, colors["black"])
    screen.blit(score_surf, (10, 10))

    if game_over:
            screen.blit(pygame.font.SysFont("bauhaus 93", 50).render("Game Over", True, colors["red"]), (WIDTH//2 - 110, HEIGHT//2 - 50))
            screen.blit(pygame.font.SysFont('bauhaus 93', 30).render("Click Anywhere To Restart", True, colors["red"]), (WIDTH//2 - 160, HEIGHT//2 - 0))
        
    pygame.display.update()

    clock.tick(60)

pygame.quit()
sys.exit()
