import pygame
import math

    
class Player:

    def __init__(self):

        self.camX = 0.0
        self.camY = 0.0
        self.speed = 0

    def playerRenderMove(self, ablak, color, size, speed, max_speed):
        screen_w = ablak.get_width()
        screen_h = ablak.get_height()

        centerX = screen_w // 2
        centerY = screen_h // 2

        friction = 0.9  # between 0 and 1

        keys = pygame.key.get_pressed()

        dx = 0
        dy = 0

        if keys[pygame.K_a]:
            dx -= 1
        if keys[pygame.K_d]:
            dx += 1
        if keys[pygame.K_w]:
            dy -= 1
        if keys[pygame.K_s]:
            dy += 1

        # Normalize input direction
        length = math.hypot(dx, dy)
        if length > 0:
            dx /= length
            dy /= length

            seb = min(speed, max_speed)

            # Set velocity based on input
            self.velX = dx * seb
            self.velY = dy * seb
        else:
            # No input → keep velocity but let friction slow it
            if not hasattr(self, "velX"):
                self.velX = 0
                self.velY = 0

        # Apply velocity to camera/player
        self.camX += self.velX
        self.camY += self.velY

        # Apply friction to velocity
        self.velX *= friction
        self.velY *= friction

        # Calculate speed
        self.speed = math.hypot(self.velX, self.velY)

        # Draw player
        pygame.draw.circle(
            ablak,
            color,
            (centerX, centerY),
            size
        )