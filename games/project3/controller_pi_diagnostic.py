"""Standalone Windows/Raspberry Pi multi-controller diagnostic.
Run: python3 controller_pi_diagnostic.py
Press controls on each connected controller. ESC quits.
A timestamped log is saved beside this script.
"""
import datetime
from pathlib import Path
import platform
import pygame

LOG = Path(__file__).resolve().parent / 'controller_diagnostic_log.txt'
pygame.init()
pygame.joystick.init()
screen = pygame.display.set_mode((800, 540))
pygame.display.set_caption('Project 3 Controller Diagnostic')
font = pygame.font.Font(None, 23)
clock = pygame.time.Clock()
controllers = {}
recent = []
axis_last = {}

try:
    from pygame._sdl2 import controller as sdl_controller
    sdl_controller.init()
except (ImportError, pygame.error):
    sdl_controller = None


def log(message):
    line = f'{datetime.datetime.now().strftime("%H:%M:%S")} {message}'
    recent.append(line)
    del recent[:-15]
    with LOG.open('a', encoding='utf-8') as file:
        file.write(line + '\n')


def add_device(index):
    try:
        joy = pygame.joystick.Joystick(index)
        joy.init()
        instance = joy.get_instance_id()
        controllers[instance] = joy
        mapped = sdl_controller.is_controller(index) if sdl_controller else 'unavailable'
        log(f'CONNECTED instance={instance} index={index} name={joy.get_name()!r} '
            f'guid={joy.get_guid()} buttons={joy.get_numbuttons()} '
            f'axes={joy.get_numaxes()} hats={joy.get_numhats()} SDL_mapped={mapped}')
    except pygame.error as exc:
        log(f'DEVICE ERROR index={index}: {exc}')


with LOG.open('w', encoding='utf-8') as file:
    file.write('Project 3 controller diagnostic\n')
log(f'Platform={platform.platform()} Pygame={pygame.version.ver} SDL={pygame.get_sdl_version()}')
for index in range(pygame.joystick.get_count()):
    add_device(index)

running = True
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT or (event.type == pygame.KEYDOWN and event.key == pygame.K_ESCAPE):
            running = False
        elif event.type == pygame.JOYDEVICEADDED:
            if not any(j.get_instance_id() == pygame.joystick.Joystick(event.device_index).get_instance_id() for j in controllers.values()):
                add_device(event.device_index)
        elif event.type == pygame.JOYDEVICEREMOVED:
            controllers.pop(event.instance_id, None)
            log(f'DISCONNECTED instance={event.instance_id}')
        elif event.type in (pygame.JOYBUTTONDOWN, pygame.JOYBUTTONUP):
            log(f'instance={event.instance_id} BUTTON {event.button} {"DOWN" if event.type == pygame.JOYBUTTONDOWN else "UP"}')
        elif event.type == pygame.JOYHATMOTION:
            log(f'instance={event.instance_id} HAT {event.hat} value={event.value}')
        elif event.type == pygame.JOYAXISMOTION:
            direction = -1 if event.value < -0.7 else (1 if event.value > 0.7 else 0)
            key = (event.instance_id, event.axis)
            if axis_last.get(key, 0) != direction:
                axis_last[key] = direction
                log(f'instance={event.instance_id} AXIS {event.axis} value={event.value:.2f}')

    screen.fill((24, 30, 42))
    lines = ['PROJECT 3 - CONTROLLER DIAGNOSTIC', 'ESC = EXIT',
             f'Detected devices: {len(controllers)}', '']
    for instance, joy in sorted(controllers.items()):
        lines.append(f'ID {instance}: {joy.get_name()}')
        lines.append(f'  GUID {joy.get_guid()}')
        lines.append(f'  {joy.get_numbuttons()} buttons / {joy.get_numaxes()} axes / {joy.get_numhats()} hats')
    lines += ['', 'Recent input events:'] + recent[-12:]
    for i, line in enumerate(lines[:26]):
        text = font.render(line[:100], True, (240, 240, 240))
        screen.blit(text, (12, 10 + i * 20))
    pygame.display.flip()
    clock.tick(60)

pygame.quit()
print(f'Diagnostic saved to: {LOG}')
