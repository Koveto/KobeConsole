"""Standalone two-player input test for KobeConsole Project 3.
Place next to input_manager.py and run: python local_input_test.py
Does not modify save data, controller settings, or the game.

1 = keyboard P1 + first controller P2
2 = first controller P1 + second controller P2
R = refresh connected controllers; Escape = exit
"""
import pygame
import input_manager as im

pygame.init()
screen = pygame.display.set_mode((800, 460))
pygame.display.set_caption('Project 3 - Local Two-Player Input Test')
font = pygame.font.Font(None, 25)
clock = pygame.time.Clock()
ACTIONS = ('UP', 'DOWN', 'LEFT', 'RIGHT', 'A', 'B', 'X', 'Y', 'L', 'R', 'ZL', 'ZR', 'PLUS', 'MINUS')
mode = 1
last = {0: 'No input yet', 1: 'No input yet'}


def assign():
    im.refresh_controllers()
    ids = list(im.DEVICES)
    if mode == 1:
        im.assign_player_device(0, 'KEYBOARD')
        im.assign_player_device(1, ids[0] if ids else None)
    else:
        im.assign_player_device(0, ids[0] if ids else None)
        im.assign_player_device(1, ids[1] if len(ids) > 1 else None)
    im.AXIS_ACTIVE.clear()


def describe(player):
    selected = im.PLAYER_DEVICES.get(player)
    if selected == 'KEYBOARD':
        return 'Keyboard'
    joy = im.get_controller(player)
    return f'{joy.get_name()} (ID {joy.get_instance_id()})' if joy else 'Not connected / not assigned'


def text_line(text, x, y, color=(240, 240, 240)):
    surface = font.render(text, True, color)
    screen.blit(surface, (x, y))


assign()
running = True
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
            continue
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_ESCAPE:
                running = False
                continue
            if event.key == pygame.K_1:
                mode = 1
                assign()
                continue
            if event.key == pygame.K_2:
                mode = 2
                assign()
                continue
            if event.key == pygame.K_r:
                assign()
                continue
        if im.process_controller_device_event(event):
            assign()
            continue
        for player in (0, 1):
            for action in ACTIONS:
                if im.get_action(event, action, player=player):
                    last[player] = action
                    break

    screen.fill((24, 30, 42))
    text_line('LOCAL INPUT TEST', 20, 18)
    text_line('1: Keyboard + controller     2: Two controllers     R: Refresh     Esc: Exit', 20, 54)
    text_line(f'Mode {mode} | Connected controllers: {len(im.DEVICES)}', 20, 95)
    for player, x in ((0, 20), (1, 410)):
        pygame.draw.rect(screen, (68, 83, 108), (x, 150, 370, 195), border_radius=10)
        text_line(f'PLAYER {player + 1}', x + 16, 168)
        text_line(describe(player)[:32], x + 16, 205)
        text_line(f'Last action: {last[player]}', x + 16, 255, (145, 238, 166))
    text_line('Each player should respond ONLY to their assigned device.', 20, 390)
    pygame.display.flip()
    clock.tick(60)
pygame.quit()
