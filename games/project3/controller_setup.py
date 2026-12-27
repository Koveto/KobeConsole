"""Standalone controller binding editor for Project 3's configurable input_manager.

Run beside input_manager.py. No game saves are touched.
Controls: Up/Down select action, Enter bind, Delete clear override,
R reset selected controller, Tab cycle devices, S save, Esc cancel/exit.
Binding listens to button, hat and axis motion from the selected device.
"""
import copy
import pygame
import input_manager as im

ACTIONS = ['A', 'B', 'X', 'Y', 'L', 'R', 'ZL', 'ZR', 'PLUS', 'MINUS',
           'LS', 'RS', 'HOME', 'SCREENSHOT', 'UP', 'DOWN', 'LEFT', 'RIGHT',
           'LEFT_STICK_UP', 'LEFT_STICK_DOWN', 'LEFT_STICK_LEFT', 'LEFT_STICK_RIGHT',
           'RIGHT_STICK_UP', 'RIGHT_STICK_DOWN', 'RIGHT_STICK_LEFT', 'RIGHT_STICK_RIGHT']
DPAD = {'UP', 'DOWN', 'LEFT', 'RIGHT'}
STICKS = set(ACTIONS[18:])
pygame.init()
screen = pygame.display.set_mode((920, 620))
pygame.display.set_caption('Project 3 - Controller Setup v2')
font = pygame.font.Font(None, 24)
clock = pygame.time.Clock()
original = copy.deepcopy(im.OVERRIDES)
working = copy.deepcopy(original)
selected_id = None
index = 0
binding = False
message = 'Select an action, press Enter, then activate a control.'


def devices():
    im.refresh_controllers()
    return list(im.DEVICES.values())


def selected():
    return im.DEVICES.get(selected_id)


def refresh_selection():
    global selected_id
    available = devices()
    if selected_id not in im.DEVICES:
        selected_id = available[0].get_instance_id() if available else None


def next_device():
    global selected_id
    available = devices()
    ids = [joy.get_instance_id() for joy in available]
    if not ids:
        selected_id = None
    elif selected_id in ids:
        selected_id = ids[(ids.index(selected_id) + 1) % len(ids)]
    else:
        selected_id = ids[0]


def effective(joy):
    base = im.PROFILES.get(im.get_controller_profile(joy))
    if base is None:
        base = im.PROFILES['POWERA_LINUX' if im.IS_LINUX else 'POWERA_WINDOWS']
    result = copy.deepcopy(base)
    override = working.get(joy.get_guid(), {})
    for section in ('buttons', 'triggers'):
        result[section].update(override.get(section, {}))
    if isinstance(result['dpad'], dict) and isinstance(override.get('dpad'), dict):
        result['dpad'].update(override['dpad'])
    elif override.get('dpad') == 'hat':
        result['dpad'] = 'hat'
    result['axis_bindings'] = override.get('axis_bindings', {})
    return result


def describe(action, profile):
    if action in STICKS:
        custom = profile['axis_bindings'].get(action)
        return f'Axis {custom[0]} {"+" if custom[1] > 0 else "-"}' if custom else 'Default stick axis'
    if action in DPAD:
        dpad = profile['dpad']
        return 'Hat 0' if dpad == 'hat' else f'Button {dpad.get(action, "-")}'
    if action in profile['buttons']:
        return f'Button {profile["buttons"][action]}'
    trigger = profile['triggers'].get(action)
    return f'Axis {trigger[0]} {"+" if trigger[1] > 0 else "-"}' if trigger else 'Unassigned'


def bind(event):
    global binding, message
    joy = selected()
    if joy is None or getattr(event, 'instance_id', None) != selected_id:
        return
    action = ACTIONS[index]
    guid = joy.get_guid()
    override = working.setdefault(guid, {})
    if event.type == pygame.JOYBUTTONDOWN:
        if action in STICKS:
            message = 'Stick directions require axis movement.'
            return
        if action in DPAD:
            override.setdefault('dpad', {})[action] = event.button
        else:
            override.setdefault('buttons', {})[action] = event.button
            override.setdefault('triggers', {}).pop(action, None)
        message = f'{action} assigned to button {event.button}. Save with S.'
    elif event.type == pygame.JOYHATMOTION and event.value != (0, 0):
        if action not in DPAD:
            return
        expected = {'UP': (0, 1), 'DOWN': (0, -1), 'LEFT': (-1, 0), 'RIGHT': (1, 0)}[action]
        if event.value != expected:
            message = f'For {action}, press the corresponding hat direction.'
            return
        override['dpad'] = 'hat'
        message = f'{action} assigned to hat 0 (all D-pad directions).'
    elif event.type == pygame.JOYAXISMOTION and abs(event.value) >= 0.85:
        sign = 1 if event.value > 0 else -1
        if action in STICKS:
            override.setdefault('axis_bindings', {})[action] = [event.axis, sign]
        elif action in ('ZL', 'ZR'):
            override.setdefault('triggers', {})[action] = [event.axis, sign]
            override.setdefault('buttons', {}).pop(action, None)
        else:
            message = 'Axis binding is supported for sticks and ZL/ZR.'
            return
        message = f'{action} assigned to axis {event.axis} sign {sign:+d}.'
    else:
        return
    binding = False


def save():
    global original, message
    im.OVERRIDES.clear()
    im.OVERRIDES.update(copy.deepcopy(working))
    try:
        im.save_controller_settings()
    except OSError as exc:
        message = f'Save failed: {exc}'
        return
    original = copy.deepcopy(working)
    message = 'Saved controller_settings.json. Restart Project 3 to use changes.'


def line(text, x, y, color=(240, 240, 240)):
    screen.blit(font.render(str(text)[:95], True, color), (x, y))


refresh_selection()
running = True
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        elif event.type in (pygame.JOYDEVICEADDED, pygame.JOYDEVICEREMOVED):
            refresh_selection()
            if binding and selected_id is None:
                binding = False
        elif binding:
            if event.type == pygame.KEYDOWN and event.key == pygame.K_ESCAPE:
                binding = False
                message = 'Binding cancelled.'
            else:
                bind(event)
        elif event.type == pygame.KEYDOWN:
            if event.key == pygame.K_ESCAPE:
                running = False
            elif event.key == pygame.K_TAB:
                next_device()
            elif event.key == pygame.K_UP:
                index = (index - 1) % len(ACTIONS)
            elif event.key == pygame.K_DOWN:
                index = (index + 1) % len(ACTIONS)
            elif event.key == pygame.K_RETURN and selected() is not None:
                binding = True
                message = f'Activate the desired control for {ACTIONS[index]} (Esc cancels).'
            elif event.key == pygame.K_r and selected() is not None:
                working.pop(selected().get_guid(), None)
                message = 'Defaults restored in preview. Press S to save.'
            elif event.key == pygame.K_DELETE and selected() is not None:
                action = ACTIONS[index]
                override = working.get(selected().get_guid(), {})
                for section in ('buttons', 'triggers', 'axis_bindings'):
                    override.get(section, {}).pop(action, None)
                if action in DPAD:
                    override.pop('dpad', None)
                message = f'{action} override removed. Press S to save.'
            elif event.key == pygame.K_s:
                save()

    screen.fill((24, 30, 42))
    joy = selected()
    line('PROJECT 3 CONTROLLER SETUP v2', 20, 12)
    line('Tab: device   Up/Down: action   Enter: bind   Delete: clear   R: defaults   S: save   Esc: exit', 20, 43)
    if joy:
        line(f'{joy.get_name()} | ID {selected_id} | {im.get_controller_profile(joy)}', 20, 78)
        line(f'GUID: {joy.get_guid()}', 20, 105)
        profile = effective(joy)
        start = max(0, min(index - 8, len(ACTIONS) - 16))
        for row, i in enumerate(range(start, min(start + 16, len(ACTIONS)))):
            action = ACTIONS[i]
            color = (145, 238, 166) if i == index else (240, 240, 240)
            line(('> ' if i == index else '  ') + action, 25, 143 + row * 25, color)
            line(describe(action, profile), 330, 143 + row * 25, color)
    else:
        line('No controllers connected. Plug one in to begin.', 20, 90)
    line(message, 20, 565, (145, 238, 166))
    pygame.display.flip()
    clock.tick(60)
pygame.quit()
