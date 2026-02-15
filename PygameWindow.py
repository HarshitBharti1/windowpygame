import pygame

#initialize required modules
pygame.init()

#set window geom
screen = pygame.display.set_mode((400, 500))

#create a loop until game is quit by user
done = False

while not done:

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()

    pygame.display.flip()