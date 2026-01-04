import pygame

debug_enabled = False
DBG_FONT = None

def init_fonts():
    global DBG_FONT
    if DBG_FONT is None:
        DBG_FONT = pygame.font.SysFont('Consolas', 18)

def handle_event(event):
    global debug_enabled
    if event.type == pygame.KEYDOWN and event.key == pygame.K_F1:
        debug_enabled = not debug_enabled

def render_debug(screen, player):
    if not debug_enabled:
        return

    if DBG_FONT is None:
        init_fonts()

    mouse_pos = pygame.mouse.get_pos()
    text = (
        f"DEBUG\n"
        f"Egér: {mouse_pos}\n"
        f"Player: X: {player.camX:.2f} Y: {player.camY:.2f}\n"
        f"Seb: {player.speed:.2f}"
    )

    text_surface = DBG_FONT.render(text, False, (255, 255, 255))
    screen.blit(text_surface, (10, 10))