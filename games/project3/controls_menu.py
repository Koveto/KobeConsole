"""Project 3 Controls submenu. Standalone from the KobeConsole launcher."""
import copy
import json
import pygame
import input_manager as im

VISIBLE = 5
CONTROLS_ROW_Y = 40
CONTROLS_ROW_SPACING = 16
CONTROLS_STATUS_Y = 130
CONTROLS_FOOTER_Y = 146
AXIS_THRESHOLD = 0.70

ACTIONS = [
    ('A', 'BUTTON A'), ('B', 'BUTTON B'), ('X', 'BUTTON X'), ('Y', 'BUTTON Y'),
    ('UP', 'D-PAD UP'), ('DOWN', 'D-PAD DOWN'), ('LEFT', 'D-PAD LEFT'), ('RIGHT', 'D-PAD RIGHT'),
    ('L', 'BUTTON L'), ('R', 'BUTTON R'), ('ZL', 'BUTTON ZL'), ('ZR', 'BUTTON ZR'),
    ('PLUS', 'BUTTON PLUS'), ('MINUS', 'BUTTON MINUS'), ('HOME', 'BUTTON HOME'),
    ('SCREENSHOT', 'SCREENSHOT'), ('LS', 'LEFT STICK BTN'), ('RS', 'RIGHT STICK BTN'),
    ('LEFT_STICK_UP', 'LEFT STICK UP'), ('LEFT_STICK_DOWN', 'LEFT STICK DOWN'),
    ('LEFT_STICK_LEFT', 'LEFT STICK LEFT'), ('LEFT_STICK_RIGHT', 'LEFT STICK RIGHT'),
    ('RIGHT_STICK_UP', 'RIGHT STICK UP'), ('RIGHT_STICK_DOWN', 'RIGHT STICK DOWN'),
    ('RIGHT_STICK_LEFT', 'RIGHT STICK LEFT'), ('RIGHT_STICK_RIGHT', 'RIGHT STICK RIGHT'),
]
DIRECTIONS = {'UP', 'DOWN', 'LEFT', 'RIGHT'}
STICKS = {a for a, _ in ACTIONS if a.startswith(('LEFT_STICK_', 'RIGHT_STICK_'))}
KEY_ATTRS = {
    'A': 'KEYBOARD_CONFIRM', 'B': 'KEYBOARD_CANCEL', 'X': 'KEYBOARD_BUTTON_X',
    'Y': 'KEYBOARD_BUTTON_Y', 'UP': 'KEYBOARD_UP', 'DOWN': 'KEYBOARD_DOWN',
    'LEFT': 'KEYBOARD_LEFT', 'RIGHT': 'KEYBOARD_RIGHT',
    'L': 'KEYBOARD_LEFT_SHOULDER_FRONT', 'R': 'KEYBOARD_RIGHT_SHOULDER_FRONT',
    'ZL': 'KEYBOARD_LEFT_SHOULDER_BACK', 'ZR': 'KEYBOARD_RIGHT_SHOULDER_BACK',
    'PLUS': 'KEYBOARD_PLUS', 'MINUS': 'KEYBOARD_MINUS',
    'HOME': 'KEYBOARD_HOME', 'SCREENSHOT': 'KEYBOARD_SCREENSHOT',
    'LS': 'KEYBOARD_LEFT_STICK_BUTTON', 'RS': 'KEYBOARD_RIGHT_STICK_BUTTON',
}
KEY_DEFAULTS = {a: getattr(im, attr) for a, attr in KEY_ATTRS.items() if hasattr(im, attr)}
AXIS_DEFAULTS = {
    'LEFT_STICK_LEFT': (0, -1), 'LEFT_STICK_RIGHT': (0, 1),
    'LEFT_STICK_UP': (1, -1), 'LEFT_STICK_DOWN': (1, 1),
    'RIGHT_STICK_LEFT': (2, -1), 'RIGHT_STICK_RIGHT': (2, 1),
    'RIGHT_STICK_UP': (3, -1), 'RIGHT_STICK_DOWN': (3, 1),
}


def _settings():
    try:
        with im.SETTINGS_PATH.open('r', encoding='utf-8') as f:
            data = json.load(f)
        return data if isinstance(data, dict) else {}
    except (OSError, ValueError):
        return {}


def apply_keyboard_bindings():
    saved = _settings().get('keyboard', {})
    if isinstance(saved, dict):
        for action, key in saved.items():
            if action in KEY_ATTRS and hasattr(im, KEY_ATTRS[action]) and type(key) is int and key >= 0:
                setattr(im, KEY_ATTRS[action], key)


def _devices():
    im.refresh_controllers()
    return list(im.DEVICES.values())


def _controller(app):
    devices = _devices()
    for joy in devices:
        if joy.get_instance_id() == app.OPTIONS_controls_device:
            return joy
    if devices:
        app.OPTIONS_controls_device = devices[0].get_instance_id()
        return devices[0]
    app.OPTIONS_controls_device = None
    return None


def initialize_controls(app):
    app.OPTIONS_controls_open = False
    app.OPTIONS_controls_index = 0
    app.OPTIONS_controls_scroll = 0
    app.OPTIONS_controls_capture = False
    app.OPTIONS_controls_armed = False
    app.OPTIONS_controls_status = ''
    app.OPTIONS_controls_device = None
    keyboard = _settings().get('keyboard', {})
    app.OPTIONS_controls_keyboard = dict(keyboard) if isinstance(keyboard, dict) else {}
    app.OPTIONS_controls_overrides = copy.deepcopy(im.OVERRIDES)
    _controller(app)


def _binding(app, action, joy):
    if joy is None:
        key = app.OPTIONS_controls_keyboard.get(action, KEY_DEFAULTS.get(action))
        return pygame.key.name(key).upper() if type(key) is int else '-'
    base = im.get_profile(joy)
    pending = app.OPTIONS_controls_overrides.get(joy.get_guid(), {})
    if action in STICKS:
        axis, sign = pending.get('axis_bindings', {}).get(action, AXIS_DEFAULTS[action])
        if action not in pending.get('axis_bindings', {}) and axis in (1, 3):
            sign *= base.get('vertical', 1)
        return f'AXIS {axis} {"+" if sign > 0 else "-"}'
    if action in DIRECTIONS:
        dpad = pending.get('dpad', base.get('dpad'))
        if dpad == 'hat':
            return 'HAT 0'
        if isinstance(dpad, dict):
            return f'BUTTON {dpad.get(action, "?")}'
    buttons = dict(base.get('buttons', {}))
    buttons.update(pending.get('buttons', {}))
    triggers = dict(base.get('triggers', {}))
    triggers.update(pending.get('triggers', {}))
    if action in pending.get('triggers', {}):
        buttons.pop(action, None)
    if action in pending.get('buttons', {}):
        triggers.pop(action, None)
    if action in buttons:
        return f'BUTTON {buttons[action]}'
    if action in triggers:
        axis, sign = triggers[action]
        return f'AXIS {axis} {"+" if sign > 0 else "-"}'
    return '-'


def draw_controls(app):
    app.screen.fill((255, 255, 255))
    joy = _controller(app)
    app.font0.draw_text(app.screen, 'CONTROLS', 10, 10)
    app.font0.draw_text(app.screen, ('KEYBOARD' if joy is None else joy.get_name().upper()[:25]), 10, 25)
    for row in range(VISIBLE):
        index = app.OPTIONS_controls_scroll + row
        if index >= len(ACTIONS):
            break
        action, label = ACTIONS[index]
        y = CONTROLS_ROW_Y + row * CONTROLS_ROW_SPACING
        app.font0.draw_text(app.screen, ('>' if index == app.OPTIONS_controls_index else ' ') + label, 10, y)
        app.font0.draw_text(app.screen, _binding(app, action, joy)[:15], 132, y)
    status = 'PRESS INPUT / ESC:CANCEL' if app.OPTIONS_controls_capture else app.OPTIONS_controls_status
    app.font0.draw_text(app.screen, status[:34], 10, CONTROLS_STATUS_Y)
    if joy is None:
        names = [pygame.key.name(app.OPTIONS_controls_keyboard.get(a, KEY_DEFAULTS.get(a, 0))).upper() for a in ('A', 'B', 'X', 'Y')]
    else:
        names = ['A', 'B', 'X', 'Y']
    footer = f'{names[0]}:EDIT {names[1]}:BACK {names[2]}:SAVE {names[3]}:RESET'
    app.font0.draw_text(app.screen, footer, 10, CONTROLS_FOOTER_Y)


def _save(app):
    # Preserve existing controller settings and unrelated settings fields.
    im.OVERRIDES.clear()
    im.OVERRIDES.update(copy.deepcopy(app.OPTIONS_controls_overrides))
    im.save_controller_settings()
    settings = _settings()
    settings['keyboard'] = dict(app.OPTIONS_controls_keyboard)
    tmp = im.SETTINGS_PATH.with_suffix('.json.tmp')
    with tmp.open('w', encoding='utf-8') as f:
        json.dump(settings, f, indent=2)
        f.write('\n')
    tmp.replace(im.SETTINGS_PATH)
    for action, key in KEY_DEFAULTS.items():
        setattr(im, KEY_ATTRS[action], key)
    apply_keyboard_bindings()
    app.OPTIONS_controls_status = 'SAVED'


def _end_capture(app, message):
    app.OPTIONS_controls_capture = False
    app.OPTIONS_controls_armed = False
    app.OPTIONS_controls_status = message


def _capture(app, event):
    # Escape works regardless of selected device and capture-arming state.
    if event.type == pygame.KEYDOWN and event.key == pygame.K_ESCAPE:
        _end_capture(app, 'CANCELLED')
        return
    if not app.OPTIONS_controls_armed:
        # Wait for release of the input that started capture. The keyboard
        # escape above is deliberately checked before this guard.
        if event.type in (pygame.KEYUP, pygame.JOYBUTTONUP):
            app.OPTIONS_controls_armed = True
        return
    action = ACTIONS[app.OPTIONS_controls_index][0]
    joy = _controller(app)
    if joy is None:
        if event.type != pygame.KEYDOWN or action in STICKS:
            return
        app.OPTIONS_controls_keyboard[action] = event.key
    else:
        if getattr(event, 'instance_id', None) != joy.get_instance_id():
            return
        pending = app.OPTIONS_controls_overrides.setdefault(joy.get_guid(), {})
        if event.type == pygame.JOYBUTTONDOWN:
            if action in STICKS:
                return
            if action in DIRECTIONS:
                dpad = pending.get('dpad')
                if not isinstance(dpad, dict):
                    dpad = dict(im.get_profile(joy).get('dpad', {})) if isinstance(im.get_profile(joy).get('dpad'), dict) else {}
                    pending['dpad'] = dpad
                dpad[action] = event.button
            else:
                pending.setdefault('buttons', {})[action] = event.button
                pending.setdefault('triggers', {}).pop(action, None)
        elif event.type == pygame.JOYHATMOTION and action in DIRECTIONS:
            directions = {'UP': (0, 1), 'DOWN': (0, -1), 'LEFT': (-1, 0), 'RIGHT': (1, 0)}
            if event.value != directions[action]:
                return
            pending['dpad'] = 'hat'
        elif event.type == pygame.JOYAXISMOTION and action in STICKS | {'ZL', 'ZR'}:
            if abs(event.value) < AXIS_THRESHOLD:
                return
            value = [event.axis, 1 if event.value > 0 else -1]
            if action in STICKS:
                pending.setdefault('axis_bindings', {})[action] = value
            else:
                pending.setdefault('triggers', {})[action] = value
                pending.setdefault('buttons', {}).pop(action, None)
        else:
            return
    _end_capture(app, 'CHANGED - SAVE')


def handle_controls(app, event):
    if app.OPTIONS_controls_capture:
        _capture(app, event)
        return
    if event.type == pygame.KEYDOWN and event.key == pygame.K_ESCAPE:
        app.OPTIONS_controls_open = False
        return
    # Keyboard remains usable even if a controller is selected.
    if event.type == pygame.KEYDOWN and event.key == pygame.K_UP or im.is_up(event):
        app.OPTIONS_controls_index = max(0, app.OPTIONS_controls_index - 1)
    elif event.type == pygame.KEYDOWN and event.key == pygame.K_DOWN or im.is_down(event):
        app.OPTIONS_controls_index = min(len(ACTIONS) - 1, app.OPTIONS_controls_index + 1)
    elif im.is_cancel(event):
        app.OPTIONS_controls_open = False
        return
    elif im.is_confirm(event):
        app.OPTIONS_controls_capture = True
        app.OPTIONS_controls_armed = False
        app.OPTIONS_controls_status = 'PRESS NEW INPUT'
        return
    elif im.is_cx(event):
        try:
            _save(app)
        except OSError:
            app.OPTIONS_controls_status = 'SAVE FAILED'
    elif im.is_vy(event):
        joy = _controller(app)
        if joy:
            app.OPTIONS_controls_overrides.pop(joy.get_guid(), None)
        else:
            app.OPTIONS_controls_keyboard.clear()
        app.OPTIONS_controls_status = 'DEFAULTS - SAVE'
    app.OPTIONS_controls_scroll = min(max(app.OPTIONS_controls_scroll, app.OPTIONS_controls_index - VISIBLE + 1), app.OPTIONS_controls_index)

apply_keyboard_bindings()
