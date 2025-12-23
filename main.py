import pygame
from player import Player
import debug

# pygame setup
pygame.init()
screen = pygame.display.set_mode((1280, 720), pygame.RESIZABLE, vsync=1)
pygame.display.set_caption('valamitankpapirpythonvalami')
clock = pygame.time.Clock()
running = True
debug.init_fonts()

#ideiglenes hatter cuccok
GRID_SIZE = 50
bg_surface = pygame.Surface((1280 + GRID_SIZE, 720 + GRID_SIZE))
bg_surface.fill((20,20,20))
for x in range(0, bg_surface.get_width(), GRID_SIZE):
    for y in range(0, bg_surface.get_height(), GRID_SIZE):
        pygame.draw.circle(bg_surface, (50,50,50), (x,y), 2)



player = Player()

while running:

    
    centerX = screen.get_width() // 2
    centerY = screen.get_height() // 2

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        debug.handle_event(event)




    screen.fill("gray")
    #placeholder amig nincs hatter

    offset_x = int(player.camX % GRID_SIZE)
    offset_y = int(player.camY % GRID_SIZE)
    screen.blit(bg_surface, (-offset_x, -offset_y))

    drawX = 300 - player.camX + centerX
    drawY = 200 - player.camY + centerY
    pygame.draw.circle(screen, 'blue', (int(drawX), int(drawY)), 30)

    # Player cuccok
    player.playerRenderMove(screen, 'red', 20, 3, 5)



    debug.render_debug(screen, player)
    pygame.display.flip()



    clock.tick(60)  # limits FPS to 60



pygame.quit()

