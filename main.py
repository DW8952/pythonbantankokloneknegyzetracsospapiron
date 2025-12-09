import pygame
from player import Player

# pygame setup
pygame.init()
screen = pygame.display.set_mode((1280, 720), pygame.RESIZABLE)
pygame.display.set_caption('valamivalamitankpapirpythonvalami')
clock = pygame.time.Clock()
running = True

playerPosX = 500
playerPosY = 500

player = Player()

while running:


    # poll for events
    # pygame.QUIT event means the user clicked X to close your window
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    # fill the screen with a color to wipe away anything from last frame
    screen.fill("gray")

    # Player cuccok
    player.playerRender(screen, 'red', playerPosX, playerPosY, 20)

    # flip() the display to put your work on screen
    pygame.display.flip()

    clock.tick(60)  # limits FPS to 60

pygame.quit()

