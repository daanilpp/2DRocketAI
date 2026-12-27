import pygame

#Pygame setup
pygame.init()
screen = pygame.display.set_mode((600, 400))
clock = pygame.time.Clock()
running = True
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False;

    screen.fill("purple")

    #RENDER GAME HERE

    #flip the screen to put your work on screen
    pygame.display.flip()

    clock.tick(60) #Limits FPS to 60
pygame.quit()