import pygame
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
enemy_surface = pygame.image.load("assets/enemy_small.png").convert_alpha()
enemy_rectangle = enemy_surface.get_frect(center = (WINDOW_WIDTH/2,WINDOW_HEIGHT/2))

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


##laser1 = Laser((x, y), 4)
lasers_group = pygame.sprite.Group()
##lasers_group.add(laser1)

###this bit basically starts up the game
running = True 
while running:
    ## frame rate
    clock.tick(60)
    ###set up the screen
    screen.fill((0,0,0))

    #display player
    screen.blit(player_surface, (player_rectangle))

    #display enemey
    screen.blit(enemy_surface, (enemy_rectangle))

    ###tracks events 
    for event in pygame.event.get():
    ##makes it easier to quit lol
        if event.type == pygame.QUIT:
            running = False


    ##updates game state by grabbing the recently pressed keys##
    keys = pygame.key.get_pressed()
    ##checks if a key was just pressed, since the other one checks for continuous key pressing
    recent_keys = pygame.key.get_just_pressed()
    ##Player Movement/Shooting 
    if keys[pygame.K_LEFT] and player_rectangle.left > 0:
        player_rectangle.left -= 5
    if keys[pygame.K_RIGHT] and player_rectangle.right < WINDOW_WIDTH:
        player_rectangle.left += 5
    if recent_keys[pygame.K_SPACE]:
        laser = Laser(player_rectangle.midtop, 4)
        lasers_group = pygame.sprite.Group()
        lasers_group.add(laser)
        lasers_group.draw(screen)
        lasers_group.update()
        print ('shots fired')



    ###Enemy logic 

    ##Score
    if recent_keys[pygame.K_SPACE]:
        score = score - 1
        print("score =", score)

    pygame.display.flip()