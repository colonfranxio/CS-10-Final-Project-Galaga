#YOYOYO WASSUP WELCOME TO OUR GAME, THE CODE MAY NOT BE PRETTY BUT ITS HOME

#SETTING UP PYGAME & DISPLAY WINDOW
import pygame
import random
import sys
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

#SCORE SETUP
high_scores = []
Score = []

#enemy setup
class Enemy(pygame.sprite.Sprite):
    def __init__(self):
        super().__init__()
        position = random.randrange(10,WINDOW_WIDTH-10)
        self.image = pygame.image.load("assets/enemy_small.png").convert_alpha()
        self.rect = self.image.get_rect(topleft = (position,0))
        self.speed = speed
    def update(self):
        self.rect.y += self.speed
        if self.rect.top > WINDOW_HEIGHT:
            self.kill()
enemy_group = pygame.sprite.Group()

#LASER SET UP
class Laser(pygame.sprite.Sprite):
    def __init__(self, position, speed):
        super().__init__()
        self.image = pygame.Surface((5,15))
        self.image.fill('red')
        self.rect = self.image.get_rect(center = position)
        self.speed = speed
    def update(self):
            self.rect.y -= self.speed
            if self.rect.bottom < 0:
                self.kill()
lasers_group = pygame.sprite.Group()

#MUSIC SET UP
pygame.mixer_music.load("sounds/music.mp3")
pygame.mixer_music.set_volume(0.2)
pygame.mixer_music.play(loops=-1)

#SOUND EFFECTS SET UP
laser_sfx = pygame.mixer.Sound("sounds/laser.mp3")
laser_sfx.set_volume(0.2)
crash_sfx = pygame.mixer.Sound("sounds/crash.mp3")
crash_sfx.set_volume(0.7)

#TEXT SET UP
font = pygame.font.Font(None, 24)
def draw_text(text, font, color, x, y):
    img = font.render(text, True, color)
    screen.blit(img, (x,y))

#SETTING UP GAME OVER
def game_over():
    running = True 
    while running:
        #frame rate
        clock.tick(60)
        #set up the screen
        screen.fill((0,0,0))

        draw_text("GOOD GAME SON!!!", font, ('white'), 250, 200)
        draw_text("press enter to go back to start", font, ('white'), 250, 250)
        draw_text("score:", font, ('white'), 250, 300)
        draw_text(str(Score), font, ('white'), 310, 300)
        draw_text(str(high_scores), font, ('white'), 350, 350)
        draw_text("high scores:", font, ('white'), 250, 350)
    
        #updates game state by grabbing the recently pressed keys
        keys = pygame.key.get_pressed()
        #checks if a key was just pressed, since the other one checks for continuous key pressing
        recent_keys = pygame.key.get_just_pressed()

        #quitting/event tracker 
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                sys.exit() 
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_RETURN:
                    return
        pygame.display.flip()


#multiple screens/game states are defined here 
game_tutorial = True
def game_loop():
    enemy_group.empty()
    lasers_group.empty()
    player_rectangle.center = (400, 500)
    running = True 
    score = 0
    shots_fired = 0 
    while running:
        #frame rate
        clock.tick(60)
        #set up the screen
        screen.fill((0,0,0))

        draw_text("score", font, ('white'), 50, 560)
        draw_text(str(score), font, ('white'), 100, 560)
        
        #updates game state by grabbing the recently pressed keys
        keys = pygame.key.get_pressed()
        #checks if a key was just pressed, since the other one checks for continuous key pressing
        recent_keys = pygame.key.get_just_pressed()

        #quitting/event tracker 
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                sys.exit() 

        #display player
        screen.blit(player_surface, (player_rectangle))

        #display enemy
        enemy_spawn = random.randrange(5,60)
        if enemy_spawn >= 54:
            enemy = Enemy()
            enemy_group.add(enemy)

        #player movement/shooting 
        if keys[pygame.K_LEFT] and player_rectangle.left > 0:
            player_rectangle.left -= 5
        if keys[pygame.K_RIGHT] and player_rectangle.right < WINDOW_WIDTH:
            player_rectangle.left += 5
        if recent_keys[pygame.K_SPACE]:
            laser = Laser(player_rectangle.midtop, 10)
            lasers_group.add(laser)
            shots_fired = shots_fired + 1
            laser_sfx.play()

        #checks for collisons 
        enemy_hit = pygame.sprite.groupcollide(enemy_group, lasers_group, True, True)
        for hit in enemy_hit:
            score = score + 5
        for enemy in enemy_group:
            if player_rectangle.colliderect(enemy.rect):
                crash_sfx.play()
                del Score [0:]
                Score.append(score)
                if not high_scores:
                    high_scores.append(score)
                else:
                    for i in range(0, len(high_scores)):
                        if score >= high_scores[i]:
                            high_scores.insert(i, score)
                            break
                        else:
                            high_scores.append(score)
                    del high_scores[3:]
                print(high_scores)
                game_over()
                return

        ##Score
        if recent_keys[pygame.K_SPACE]:
            score = score - 1
            print("score =", score)

        lasers_group.draw(screen)
        lasers_group.update()
        enemy_group.draw(screen)
        enemy_group.update()
        pygame.display.flip()

###this bit basically starts up the game starting in the tutorial screen
running = True 
while running:
    ## frame rate
    clock.tick(60)

    ###set up the screen
    screen.fill((0,0,0))

    #quitting/event tracker 
    for event in pygame.event.get():
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_RETURN:
               game_tutorial = False
        elif event.type == pygame.QUIT:
            running = False

    ##displays the game tutorial 
    if game_tutorial == True:
        draw_text("HELLO, WELCOME TO GALAGA!!!", font, ('white'), 300, 200)
        draw_text("use the arrow keys to move", font, ('white'), 300, 250)
        draw_text("press space to shoot ", font, ('white'), 300, 300)
        draw_text("press enter to begin!", font, ('white'), 300, 350)

    else:
        ##deletes the game tutorial and starts up the actual game
        pass
        game_loop()
        game_tutorial = True

    pygame.display.flip()