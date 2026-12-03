import pygame
pygame.init()
clock = pygame.time.Clock()
screen = pygame.display.set_mode((800, 600))

##PLAYER SET UP##
Player = pygame.image.load("test.png")
speed = 5
x = 400
y = 500

###laser setup 
laser_surf = pygame.Surface((10, 20))
laser_surf.fill('red')
laser_speed = 400

###this bit basically starts up the game
running = True 
while running: 
    ###set up the screen
    screen.fill((0,0,0))

    #display player
    screen.blit(Player, (x, y))
    pygame.display.flip()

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

    if keys[pygame.K_LEFT]:
        x -= speed
    if keys[pygame.K_RIGHT]:
        x += speed
    if recent_keys[pygame.K_SPACE]:
        print ('shots fired')



    ###Enemy logic 

    ##High score 

    ## frame rate
    clock.tick(60)