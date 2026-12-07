import pygame
import random
pygame.init()
clock = pygame.time.Clock()
WINDOW_WIDTH=800
WINDOW_HEIGHT=600
screen = pygame.display.set_mode((WINDOW_WIDTH, WINDOW_HEIGHT))

##PLAYER SET UP##
x = 400
y = 500
player_surface = pygame.image.load("assets/ship.png").convert_alpha()
player_rectangle = player_surface.get_frect(center = (x,500))
speed = 5
score = 0
shots_fired = 0

###enemy setup
class Enemy(pygame.sprite.Sprite):
    def __init__(self):
        super().__init__()
        position = random.randrange(5,WINDOW_WIDTH-5)
        self.image = pygame.image.load("assets/enemy_small.png").convert_alpha()
        self.rect = self.image.get_rect(topleft = (position,0))
        self.speed = speed
    def update(self):
        self.rect.y += self.speed
enemy_group = pygame.sprite.Group()

##LASER SET UP##
class Laser(pygame.sprite.Sprite):
    def __init__(self, position, speed):
        super().__init__()
        self.image = pygame.Surface((5,15))
        self.image.fill('red')
        self.rect = self.image.get_rect(center = position)
        self.speed = speed

    def update(self):
        self.rect.y -= self.speed
lasers_group = pygame.sprite.Group()

#play music
pygame.mixer_music.load("sounds/music.mp3")
pygame.mixer_music.set_volume(0.2)
pygame.mixer_music.play(loops=-1)

#set up sound fx
laser_sfx = pygame.mixer.Sound("sounds/laser.mp3")
laser_sfx.set_volume(0.2)

##checks for collisions
##enemy_hit = pygame.sprite.spritecollideany(en, lasers_group)

###this bit basically starts up the game
running = True 
while running:
    ## frame rate
    clock.tick(60)
    ###set up the screen
    screen.fill((0,0,0))

    #display player
    screen.blit(player_surface, (player_rectangle))

    #display enemy
    enemy_spawn = random.randrange(0,60)
    if enemy_spawn >= 54:
        enemy = Enemy()
        enemy_group.add(enemy)

    #quitting 
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    ##updates game state by grabbing the recently pressed keys
    keys = pygame.key.get_pressed()

    ##checks if a key was just pressed, since the other one checks for continuous key pressing
    recent_keys = pygame.key.get_just_pressed()

    ##Player Movement/Shooting 
    if keys[pygame.K_LEFT] and player_rectangle.left > 0:
        player_rectangle.left -= 5
    if keys[pygame.K_RIGHT] and player_rectangle.right < WINDOW_WIDTH:
        player_rectangle.left += 5
    if recent_keys[pygame.K_SPACE]:
        laser = Laser(player_rectangle.midtop, 10)
        lasers_group.add(laser)
        shots_fired = shots_fired + 1
        laser_sfx.play()
        print (shots_fired)

    #checks for collisons 
    enemy_hit = pygame.sprite.groupcollide(enemy_group, lasers_group, True, True)
    for hit in enemy_hit:
        score = score + 5

    ##Score
    if recent_keys[pygame.K_SPACE]:
        score = score - 1
        print("score =", score)

    lasers_group.draw(screen)
    lasers_group.update()
    enemy_group.draw(screen)
    enemy_group.update()
    pygame.display.flip()