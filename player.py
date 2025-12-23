import pygame
import math

    
class Player:

    def __init__(self):

        self.camX = 0.0
        self.camY = 0.0

    def playerRenderMove(self, ablak, color, size, speed, max_speed):
        screen_w = ablak.get_width()
        screen_h = ablak.get_height()

        centerX = screen_w // 2
        centerY = screen_h // 2

        mouseX, mouseY = pygame.mouse.get_pos()

        dx = mouseX - centerX
        dy = mouseY - centerY

        tav = math.hypot(dx, dy)

        if tav > 0.5:
            dx /= tav
            dy /= tav

            seb = min(speed, max_speed)

            self.camX += dx * seb
            self.camY += dy * seb



        pygame.draw.circle(
            ablak,
            color,
            (centerX, centerY),
            size
        )
