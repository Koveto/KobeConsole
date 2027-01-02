"""KobeConsole / Project 3 input manager, standalone-compatible.

Raw Pygame joystick mappings measured on Windows and Raspberry Pi.
The existing is_* action API remains available. Future local multiplayer can
use get_action(event, action, player=1) after assigning player devices.
"""
import json
import platform
from pathlib import Path
import pygame

IS_WINDOWS = platform.system() == 'Windows'
IS_LINUX = platform.system() == 'Linux'
INPUT_DEVICE_KEYBOARD = 'KEYBOARD'
INPUT_DEVICE_CONTROLLER = 'CONTROLLER'
ACTIVE_INPUT_DEVICE = INPUT_DEVICE_KEYBOARD

KEYBOARD_CONFIRM = pygame.K_z
KEYBOARD_CANCEL = pygame.K_x
KEYBOARD_BUTTON_X = pygame.K_c
KEYBOARD_BUTTON_Y = pygame.K_v
KEYBOARD_WINDOW_TOGGLE = pygame.K_1
KEYBOARD_LEFT_SHOULDER_FRONT = pygame.K_a
KEYBOARD_RIGHT_SHOULDER_FRONT = pygame.K_s
KEYBOARD_LEFT_SHOULDER_BACK = pygame.K_d
KEYBOARD_RIGHT_SHOULDER_BACK = pygame.K_f
KEYBOARD_PLUS = KEYBOARD_SKIP_SONG = pygame.K_e
KEYBOARD_MINUS = KEYBOARD_MUTE = pygame.K_r
KEYBOARD_LEFT_STICK_BUTTON = pygame.K_1
KEYBOARD_RIGHT_STICK_BUTTON = pygame.K_2
KEYBOARD_UP, KEYBOARD_DOWN = pygame.K_UP, pygame.K_DOWN
KEYBOARD_LEFT, KEYBOARD_RIGHT = pygame.K_LEFT, pygame.K_RIGHT
KEYBOARD_ENTER, KEYBOARD_ESCAPE, KEYBOARD_QUIT = pygame.K_RETURN, pygame.K_ESCAPE, pygame.K_q
KEYBOARD_HOME = pygame.K_q
KEYBOARD_SCREENSHOT = pygame.K_w

INPUT_CONFIRM, INPUT_CANCEL = 'CONFIRM', 'CANCEL'
INPUT_BUTTON_X, INPUT_BUTTON_Y = 'BUTTON_X', 'BUTTON_Y'
INPUT_LEFT_SHOULDER_FRONT = 'LEFT_SHOULDER_FRONT'
INPUT_RIGHT_SHOULDER_FRONT = 'RIGHT_SHOULDER_FRONT'
INPUT_LEFT_SHOULDER_BACK = 'LEFT_SHOULDER_BACK'
INPUT_RIGHT_SHOULDER_BACK = 'RIGHT_SHOULDER_BACK'
INPUT_PLUS, INPUT_MINUS = 'PLUS', 'MINUS'
INPUT_HOME, INPUT_SCREENSHOT = 'HOME', 'SCREENSHOT'
INPUT_LEFT_STICK_BUTTON, INPUT_RIGHT_STICK_BUTTON = 'LEFT_STICK_BUTTON', 'RIGHT_STICK_BUTTON'

KEYBOARD_INPUT_LABELS = {
    INPUT_CONFIRM: 'Z', INPUT_CANCEL: 'X', INPUT_BUTTON_X: 'C', INPUT_BUTTON_Y: 'V',
    INPUT_LEFT_SHOULDER_FRONT: 'A', INPUT_RIGHT_SHOULDER_FRONT: 'S',
    INPUT_LEFT_SHOULDER_BACK: 'D', INPUT_RIGHT_SHOULDER_BACK: 'F',
    INPUT_PLUS: 'E', INPUT_MINUS: 'R', INPUT_HOME: 'Q', INPUT_SCREENSHOT: 'W', INPUT_LEFT_STICK_BUTTON: '1',
    INPUT_RIGHT_STICK_BUTTON: '2',
}
CONTROLLER_INPUT_LABELS = {
    INPUT_CONFIRM: 'A', INPUT_CANCEL: 'B', INPUT_BUTTON_X: 'X', INPUT_BUTTON_Y: 'Y',
    INPUT_LEFT_SHOULDER_FRONT: 'L', INPUT_RIGHT_SHOULDER_FRONT: 'R',
    INPUT_LEFT_SHOULDER_BACK: 'ZL', INPUT_RIGHT_SHOULDER_BACK: 'ZR',
    INPUT_PLUS: '+', INPUT_MINUS: '-', INPUT_HOME: 'HOME', INPUT_SCREENSHOT: 'CAPTURE', INPUT_LEFT_STICK_BUTTON: 'LS',
    INPUT_RIGHT_STICK_BUTTON: 'RS',
}

STICK_PRESS_THRESHOLD = 0.65
STICK_RELEASE_THRESHOLD = 0.3
TRIGGER_PRESS_THRESHOLD = 0.8
TRIGGER_RELEASE_THRESHOLD = -0.5
CONTROLLER_LEFT_STICK_X_AXIS = 0
CONTROLLER_LEFT_STICK_Y_AXIS = 1
CONTROLLER_RIGHT_STICK_X_AXIS = 2
CONTROLLER_RIGHT_STICK_Y_AXIS = 3

# The legacy constants are retained for any other modules importing them.
if IS_LINUX:
    CONTROLLER_A, CONTROLLER_B, CONTROLLER_X, CONTROLLER_Y = 2, 1, 3, 0
    CONTROLLER_MINUS, CONTROLLER_PLUS, CONTROLLER_HOME, CONTROLLER_SCREENSHOT = 8, 9, 12, 13
    CONTROLLER_LEFT_STICK_BUTTON, CONTROLLER_RIGHT_STICK_BUTTON = 10, 11
    CONTROLLER_LEFT_SHOULDER_FRONT, CONTROLLER_RIGHT_SHOULDER_FRONT = 4, 5
    CONTROLLER_LEFT_SHOULDER_BACK_BUTTON, CONTROLLER_RIGHT_SHOULDER_BACK_BUTTON = 6, 7
    CONTROLLER_LEFT_SHOULDER_BACK_AXIS = CONTROLLER_RIGHT_SHOULDER_BACK_AXIS = None
    CONTROLLER_DPAD_LEFT, CONTROLLER_DPAD_RIGHT = (-1, 0), (1, 0)
    CONTROLLER_DPAD_UP, CONTROLLER_DPAD_DOWN = (0, 1), (0, -1)
else:
    CONTROLLER_A, CONTROLLER_B, CONTROLLER_X, CONTROLLER_Y = 0, 1, 2, 3
    CONTROLLER_MINUS, CONTROLLER_HOME, CONTROLLER_PLUS, CONTROLLER_SCREENSHOT = 4, 5, 6, 15
    CONTROLLER_LEFT_STICK_BUTTON, CONTROLLER_RIGHT_STICK_BUTTON = 7, 8
    CONTROLLER_LEFT_SHOULDER_FRONT, CONTROLLER_RIGHT_SHOULDER_FRONT = 9, 10
    CONTROLLER_LEFT_SHOULDER_BACK_BUTTON = CONTROLLER_RIGHT_SHOULDER_BACK_BUTTON = None
    CONTROLLER_LEFT_SHOULDER_BACK_AXIS, CONTROLLER_RIGHT_SHOULDER_BACK_AXIS = 4, 5
    CONTROLLER_DPAD_UP, CONTROLLER_DPAD_DOWN = 11, 12
    CONTROLLER_DPAD_LEFT, CONTROLLER_DPAD_RIGHT = 13, 14

# Mapping fields: buttons (logical action -> raw button), dpad (button or hat),
# axes (axis index, polarity where +1 means positive axis value is positive direction).
def profile(buttons, dpad, vertical=1, triggers=None):
    return {'buttons': buttons, 'dpad': dpad, 'vertical': vertical,
            'triggers': triggers or {}}

PROFILES = {
    'POWERA_WINDOWS': profile(
        dict(A=0, B=1, X=2, Y=3, L=9, R=10, MINUS=4, PLUS=6,
             HOME=5, SCREENSHOT=15, LS=7, RS=8),
        dict(UP=11, DOWN=12, LEFT=13, RIGHT=14),
        triggers={'ZL': (4, 1), 'ZR': (5, 1)}),
    'POWERA_LINUX': profile(
        dict(A=2, B=1, X=3, Y=0, L=4, R=5, ZL=6, ZR=7,
             MINUS=8, PLUS=9, HOME=12, SCREENSHOT=13, LS=10, RS=11), 'hat'),
    'SWITCH_1_PRO_LINUX': profile(
        dict(A=1, B=0, X=2, Y=3, L=5, R=6, ZL=7, ZR=8,
             MINUS=9, PLUS=10, HOME=11, SCREENSHOT=4, LS=12, RS=13), 'hat'),
    'SWITCH_2_PRO_WINDOWS': profile(
        dict(A=1, B=0, X=3, Y=2, L=12, R=4, ZL=13, ZR=5,
             MINUS=14, PLUS=6, HOME=16, SCREENSHOT=17, LS=15, RS=7),
        dict(UP=11, DOWN=8, LEFT=10, RIGHT=9), vertical=-1),
    # Pi recognizes this controller but no input events were observed.
    'SWITCH_2_PRO_LINUX': profile({}, 'hat'),
}
GUID_PROFILES = {
    '0300c6a9d620000011a7000000026800': 'POWERA_WINDOWS',
    '0300c6a9d620000011a7000011010000': 'POWERA_LINUX',
    '0300bb977e0500000920000011810000': 'SWITCH_1_PRO_LINUX',
    '0300bbe87e0500006920000000000000': 'SWITCH_2_PRO_WINDOWS',
    '030002697e0500006920000011010000': 'SWITCH_2_PRO_LINUX',
}
SWITCH_2_PRO_WINDOWS_GUID = '0300bbe87e0500006920000000000000'
POWERA_WINDOWS_GUID = '0300c6a9d620000011a7000000026800'
SWITCH_1_PRO_LINUX_GUID = '0300bb977e0500000920000011810000'
SWITCH_2_PRO_LINUX_GUID = '030002697e0500006920000011010000'
POWERA_LINUX_GUID = '0300c6a9d620000011a7000011010000'

# Do not write preferences on import. Settings are local and optional.
SETTINGS_PATH = Path(__file__).resolve().parent / 'controller_settings.json'
OVERRIDES = {}
PLAYER_DEVICES = {0: 'AUTO'}
DEVICES = {}                 # instance ID -> initialized joystick
AXIS_ACTIVE = {}             # (instance ID, action) -> bool


def load_controller_settings():
    global OVERRIDES, PLAYER_DEVICES
    if not SETTINGS_PATH.is_file():
        return
    try:
        with SETTINGS_PATH.open('r', encoding='utf-8') as file:
            settings = json.load(file)
        OVERRIDES = settings.get('profiles', {}) if isinstance(settings.get('profiles', {}), dict) else {}
        assignments = settings.get('players', {})
        if isinstance(assignments, dict):
            PLAYER_DEVICES = {int(k): v for k, v in assignments.items() if str(k).isdigit()}
            PLAYER_DEVICES.setdefault(0, 'AUTO')
    except (OSError, ValueError, TypeError):
        OVERRIDES = {}
        PLAYER_DEVICES = {0: 'AUTO'}


def save_controller_settings():
    # Persist stable GUIDs, never transient joystick instance IDs.
    persistent_players = {}
    for player, device in PLAYER_DEVICES.items():
        if isinstance(device, int):
            joy = DEVICES.get(device)
            if joy is not None:
                persistent_players[str(player)] = joy.get_guid()
        elif isinstance(device, str):
            persistent_players[str(player)] = device
    data = {'version': 1, 'profiles': OVERRIDES,
            'players': persistent_players}
    temporary = SETTINGS_PATH.with_suffix('.json.tmp')
    with temporary.open('w', encoding='utf-8') as file:
        json.dump(data, file, indent=2)
        file.write('\n')
    temporary.replace(SETTINGS_PATH)


def refresh_controllers():
    """Refresh device registry without changing existing player assignments."""
    if not pygame.joystick.get_init():
        pygame.joystick.init()
    found = {}
    for index in range(pygame.joystick.get_count()):
        try:
            joy = pygame.joystick.Joystick(index)
            if not joy.get_init():
                joy.init()
            found[joy.get_instance_id()] = joy
        except pygame.error:
            continue
    removed = set(DEVICES) - set(found)
    DEVICES.clear()
    DEVICES.update(found)
    for key in list(AXIS_ACTIVE):
        if isinstance(key, tuple) and key[0] in removed:
            del AXIS_ACTIVE[key]
    return DEVICES


def process_controller_device_event(event):
    if event.type in (pygame.JOYDEVICEADDED, pygame.JOYDEVICEREMOVED):
        refresh_controllers()
        return True
    return False


def get_controller(player=0):
    refresh_controllers()
    selection = PLAYER_DEVICES.get(player, 'AUTO' if player == 0 else None)
    if selection == 'KEYBOARD' or selection is None:
        return None
    if isinstance(selection, int):
        return DEVICES.get(selection)
    if selection not in ('AUTO', 'KEYBOARD'):
        for joy in DEVICES.values():
            if joy.get_guid() == selection:
                return joy
        return None
    return next(iter(DEVICES.values()), None)


def assign_player_device(player, device):
    """device: 'KEYBOARD', 'AUTO', a current instance ID, or a GUID."""
    PLAYER_DEVICES[int(player)] = device


def get_controller_profile(controller=None):
    controller = controller or get_controller()
    if controller is None:
        return 'NONE'
    return GUID_PROFILES.get(controller.get_guid(), 'DEFAULT')


def get_profile(controller):
    """Merge validated local overrides without mutating built-in profiles."""
    name = get_controller_profile(controller)
    base = PROFILES.get(name, PROFILES['POWERA_LINUX' if IS_LINUX else 'POWERA_WINDOWS'])
    override = OVERRIDES.get(controller.get_guid(), {})
    if not isinstance(override, dict):
        override = {}
    merged = {
        'buttons': dict(base['buttons']),
        'dpad': dict(base['dpad']) if isinstance(base['dpad'], dict) else base['dpad'],
        'vertical': base['vertical'],
        'triggers': dict(base['triggers']),
        'axis_bindings': {},
    }
    for action, number in override.get('buttons', {}).items():
        if isinstance(number, int) and not isinstance(number, bool) and 0 <= number < controller.get_numbuttons():
            merged['buttons'][action] = number
            merged['triggers'].pop(action, None)
    for action, value in override.get('triggers', {}).items():
        if (isinstance(value, (list, tuple)) and len(value) == 2
                and isinstance(value[0], int) and 0 <= value[0] < controller.get_numaxes()
                and value[1] in (-1, 1)):
            merged['triggers'][action] = (value[0], value[1])
            merged['buttons'].pop(action, None)
    dpad = override.get('dpad')
    if dpad == 'hat' and controller.get_numhats() > 0:
        merged['dpad'] = 'hat'
    elif isinstance(dpad, dict):
        if not isinstance(merged['dpad'], dict):
            merged['dpad'] = {}
        for direction, number in dpad.items():
            if direction in ('UP', 'DOWN', 'LEFT', 'RIGHT') and isinstance(number, int) and 0 <= number < controller.get_numbuttons():
                merged['dpad'][direction] = number
    for action, value in override.get('axis_bindings', {}).items():
        if (action in STICK_DIRECTIONS and isinstance(value, (list, tuple))
                and len(value) == 2 and isinstance(value[0], int)
                and 0 <= value[0] < controller.get_numaxes() and value[1] in (-1, 1)):
            merged['axis_bindings'][action] = (value[0], value[1])
    if override.get('vertical') in (-1, 1):
        merged['vertical'] = override['vertical']
    return merged


STICK_DIRECTIONS = {
    'LEFT_STICK_LEFT': (0, -1), 'LEFT_STICK_RIGHT': (0, 1),
    'LEFT_STICK_UP': (1, -1), 'LEFT_STICK_DOWN': (1, 1),
    'RIGHT_STICK_LEFT': (2, -1), 'RIGHT_STICK_RIGHT': (2, 1),
    'RIGHT_STICK_UP': (3, -1), 'RIGHT_STICK_DOWN': (3, 1),
}

def set_active_input_device(input_device):
    global ACTIVE_INPUT_DEVICE
    if input_device in (INPUT_DEVICE_KEYBOARD, INPUT_DEVICE_CONTROLLER):
        ACTIVE_INPUT_DEVICE = input_device


def using_keyboard_labels():
    return ACTIVE_INPUT_DEVICE == INPUT_DEVICE_KEYBOARD


def using_controller():
    return get_controller() is not None


def using_controller_labels():
    return ACTIVE_INPUT_DEVICE == INPUT_DEVICE_CONTROLLER and using_controller()


def get_controller_name():
    controller = get_controller()
    return controller.get_name() if controller else None


def get_input_label(action):
    """Show the currently assigned keyboard key or logical gamepad button.

    The most recent recognized input chooses the device; changing a keyboard
    binding in Options updates the label immediately without restarting.
    """
    if using_controller_labels():
        return CONTROLLER_INPUT_LABELS.get(action, '?')

    keys = {
        INPUT_CONFIRM: KEYBOARD_CONFIRM,
        INPUT_CANCEL: KEYBOARD_CANCEL,
        INPUT_BUTTON_X: KEYBOARD_BUTTON_X,
        INPUT_BUTTON_Y: KEYBOARD_BUTTON_Y,
        INPUT_LEFT_SHOULDER_FRONT: KEYBOARD_LEFT_SHOULDER_FRONT,
        INPUT_RIGHT_SHOULDER_FRONT: KEYBOARD_RIGHT_SHOULDER_FRONT,
        INPUT_LEFT_SHOULDER_BACK: KEYBOARD_LEFT_SHOULDER_BACK,
        INPUT_RIGHT_SHOULDER_BACK: KEYBOARD_RIGHT_SHOULDER_BACK,
        INPUT_PLUS: KEYBOARD_PLUS,
        INPUT_MINUS: KEYBOARD_MINUS,
        INPUT_HOME: KEYBOARD_HOME,
        INPUT_SCREENSHOT: KEYBOARD_SCREENSHOT,
        INPUT_LEFT_STICK_BUTTON: KEYBOARD_LEFT_STICK_BUTTON,
        INPUT_RIGHT_STICK_BUTTON: KEYBOARD_RIGHT_STICK_BUTTON,
    }
    key = keys.get(action)
    if key is None:
        return '?'
    return pygame.key.name(key).upper()

def get_input_hint(action, description):
    return f'{get_input_label(action)}:{description}'


def get_launcher_text():
    nav = 'D-PAD/STICK' if using_controller_labels() else 'ARROWS'
    return f'{nav} = SELECT {get_input_label(INPUT_CONFIRM)} = LAUNCH {get_input_label(INPUT_CANCEL)} = EXIT'


def is_keyboard(event, key):
    pressed = event.type == pygame.KEYDOWN and event.key == key
    if pressed:
        set_active_input_device(INPUT_DEVICE_KEYBOARD)
    return pressed


def event_controller(event):
    if event.type not in (pygame.JOYBUTTONDOWN, pygame.JOYBUTTONUP,
                          pygame.JOYAXISMOTION, pygame.JOYHATMOTION):
        return None
    instance = getattr(event, 'instance_id', None)
    if instance not in DEVICES:
        refresh_controllers()
    return DEVICES.get(instance)


def matches_player(event, player=0):
    controller = event_controller(event)
    if controller is None:
        return None
    selection = PLAYER_DEVICES.get(player, 'AUTO' if player == 0 else None)
    if selection == 'AUTO':
        selected = get_controller(player)
        if selected is None:
            return None
        return (
            controller
            if selected.get_instance_id() == controller.get_instance_id()
            else None
        )
    if isinstance(selection, int):
        return controller if controller.get_instance_id() == selection else None
    if isinstance(selection, str) and selection not in ('KEYBOARD', 'AUTO'):
        return controller if controller.get_guid() == selection else None
    return None


def controller_button(event, action, player=0):
    joy = matches_player(event, player)
    if joy is None or event.type != pygame.JOYBUTTONDOWN:
        return False
    button = get_profile(joy)['buttons'].get(action)
    pressed = button is not None and event.button == button
    if pressed:
        set_active_input_device(INPUT_DEVICE_CONTROLLER)
    return pressed


def controller_dpad(event, direction, player=0):
    joy = matches_player(event, player)
    if joy is None:
        return False
    dpad = get_profile(joy)['dpad']
    if dpad == 'hat':
        vectors = {'UP': (0, 1), 'DOWN': (0, -1),
                   'LEFT': (-1, 0), 'RIGHT': (1, 0)}
        pressed = event.type == pygame.JOYHATMOTION and event.value == vectors[direction]
    else:
        pressed = event.type == pygame.JOYBUTTONDOWN and event.button == dpad.get(direction)
    if pressed:
        set_active_input_device(INPUT_DEVICE_CONTROLLER)
    return pressed


def controller_axis(event, axis, direction, state_name, player=0):
    joy = matches_player(event, player)
    if joy is None or event.type != pygame.JOYAXISMOTION or event.axis != axis:
        return False
    key = (joy.get_instance_id(), state_name)
    value = event.value * direction
    if value > STICK_PRESS_THRESHOLD and not AXIS_ACTIVE.get(key, False):
        AXIS_ACTIVE[key] = True
        set_active_input_device(INPUT_DEVICE_CONTROLLER)
        return True
    if value < STICK_RELEASE_THRESHOLD:
        AXIS_ACTIVE[key] = False
    return False


def controller_trigger(event, name, player=0):
    joy = matches_player(event, player)
    if joy is None:
        return False
    config = get_profile(joy)['triggers'].get(name)
    if config is None:
        return False
    axis, sign = config
    # Trigger axes may rest at -1; only fire near their pressed extreme.
    if event.type != pygame.JOYAXISMOTION or event.axis != axis:
        return False
    key = (joy.get_instance_id(), name)
    value = event.value * sign
    if value > TRIGGER_PRESS_THRESHOLD and not AXIS_ACTIVE.get(key, False):
        AXIS_ACTIVE[key] = True
        set_active_input_device(INPUT_DEVICE_CONTROLLER)
        return True
    if value < 0.3:
        AXIS_ACTIVE[key] = False
    return False


def controller_direction(event, name, player=0):
    joy = matches_player(event, player)
    if joy is None or name not in STICK_DIRECTIONS:
        return False
    mapping = get_profile(joy)
    custom = mapping['axis_bindings'].get(name)
    if custom is not None:
        axis, direction = custom
    else:
        axis, direction = STICK_DIRECTIONS[name]
        if axis in (1, 3):
            direction *= mapping['vertical']
    return controller_axis(event, axis, direction, name, player)

def is_controller_button(event, button):
    # Legacy numeric helper: new game code should use controller_button(action).
    joy = matches_player(event)
    pressed = joy is not None and button is not None and event.type == pygame.JOYBUTTONDOWN and event.button == button
    if pressed:
        set_active_input_device(INPUT_DEVICE_CONTROLLER)
    return pressed


def is_controller_hat(event, value):
    joy = matches_player(event)
    pressed = joy is not None and event.type == pygame.JOYHATMOTION and event.value == value
    if pressed:
        set_active_input_device(INPUT_DEVICE_CONTROLLER)
    return pressed


def is_controller_axis_direction(event, axis, direction, state_name):
    return controller_axis(event, axis, direction, state_name)


def is_controller_trigger(event, axis, state_name):
    return axis is not None and controller_axis(event, axis, 1, state_name)


def is_controller_button_held(button):
    joy = get_controller()
    return bool(joy and isinstance(button, int) and 0 <= button < joy.get_numbuttons() and joy.get_button(button))


def held_action(name, player=0):
    joy = get_controller(player)
    if joy is None:
        return False
    button = get_profile(joy)['buttons'].get(name)
    return bool(button is not None and 0 <= button < joy.get_numbuttons() and joy.get_button(button))


def is_button_x_held():
    return bool(pygame.key.get_pressed()[KEYBOARD_BUTTON_X]) or held_action('X')


def is_button_y_held():
    return bool(pygame.key.get_pressed()[KEYBOARD_BUTTON_Y]) or held_action('Y')


def is_reset_save_hold_active():
    return is_button_x_held() and is_button_y_held()


def get_action(event, action, player=0):
    """Future-ready action API; player 0 also accepts keyboard by default."""
    keyboard = {
        'UP': (KEYBOARD_UP,), 'DOWN': (KEYBOARD_DOWN,),
        'LEFT': (KEYBOARD_LEFT,), 'RIGHT': (KEYBOARD_RIGHT,),
        'A': (KEYBOARD_CONFIRM, KEYBOARD_ENTER),
        'B': (KEYBOARD_CANCEL, KEYBOARD_ESCAPE),
        'X': (KEYBOARD_BUTTON_X,), 'Y': (KEYBOARD_BUTTON_Y,),
        'L': (KEYBOARD_LEFT_SHOULDER_FRONT,),
        'R': (KEYBOARD_RIGHT_SHOULDER_FRONT,),
        'ZL': (KEYBOARD_LEFT_SHOULDER_BACK,),
        'ZR': (KEYBOARD_RIGHT_SHOULDER_BACK,),
        'PLUS': (KEYBOARD_PLUS,), 'MINUS': (KEYBOARD_MINUS,),
        'LS': (KEYBOARD_LEFT_STICK_BUTTON,),
        'RS': (KEYBOARD_RIGHT_STICK_BUTTON,),
        'HOME': (KEYBOARD_HOME,), 'SCREENSHOT': (KEYBOARD_SCREENSHOT,),
    }
    selection = PLAYER_DEVICES.get(player, 'AUTO' if player == 0 else None)
    if (selection == 'KEYBOARD' or (player == 0 and selection == 'AUTO')):
        if any(is_keyboard(event, key) for key in keyboard.get(action, ())):
            return True
    if action in ('UP', 'DOWN', 'LEFT', 'RIGHT'):
        stick = controller_direction(event, 'LEFT_STICK_' + action, player)
        return stick or controller_dpad(event, action, player)
    if action in ('ZL', 'ZR'):
        return controller_button(event, action, player) or controller_trigger(event, action, player)
    return controller_button(event, action, player)


def is_up(event): return get_action(event, 'UP')
def is_down(event): return get_action(event, 'DOWN')
def is_left(event): return get_action(event, 'LEFT')
def is_right(event): return get_action(event, 'RIGHT')
def is_confirm(event): return get_action(event, 'A')
def is_cancel(event): return get_action(event, 'B')
def is_cx(event): return get_action(event, 'X')
def is_vy(event): return get_action(event, 'Y')
def is_cvxy(event): return is_cx(event) or is_vy(event)
def is_left_shoulder_front(event): return get_action(event, 'L')
def is_right_shoulder_front(event): return get_action(event, 'R')
def is_left_shoulder_back(event): return get_action(event, 'ZL')
def is_right_shoulder_back(event): return get_action(event, 'ZR')
def is_plus(event): return get_action(event, 'PLUS')
def is_minus(event): return get_action(event, 'MINUS')
def is_left_stick_button(event): return get_action(event, 'LS')
def is_right_stick_button(event): return get_action(event, 'RS')
def is_window_toggle(event): return is_left_stick_button(event)
def is_controller_left_stick_left(event): return controller_direction(event, 'LEFT_STICK_LEFT')
def is_controller_left_stick_right(event): return controller_direction(event, 'LEFT_STICK_RIGHT')
def is_controller_left_stick_up(event): return controller_direction(event, 'LEFT_STICK_UP')
def is_controller_left_stick_down(event): return controller_direction(event, 'LEFT_STICK_DOWN')
def is_controller_right_stick_left(event): return controller_direction(event, 'RIGHT_STICK_LEFT')
def is_controller_right_stick_right(event): return controller_direction(event, 'RIGHT_STICK_RIGHT')
def is_controller_right_stick_up(event): return controller_direction(event, 'RIGHT_STICK_UP')
def is_controller_right_stick_down(event): return controller_direction(event, 'RIGHT_STICK_DOWN')
def is_controller_dpad_left(event): return controller_dpad(event, 'LEFT')
def is_controller_dpad_right(event): return controller_dpad(event, 'RIGHT')
def is_controller_dpad_up(event): return controller_dpad(event, 'UP')
def is_controller_dpad_down(event): return controller_dpad(event, 'DOWN')
def is_right_stick_left(event): return is_controller_right_stick_left(event)
def is_right_stick_right(event): return is_controller_right_stick_right(event)
def is_right_stick_up(event): return is_controller_right_stick_up(event)
def is_right_stick_down(event): return is_controller_right_stick_down(event)
def is_quit(event): return event.type == pygame.QUIT or get_action(event, 'HOME')
def is_screenshot(event): return get_action(event, 'SCREENSHOT')
def is_mute_toggle(event): return is_minus(event)
def is_skip_song(event): return is_plus(event)
def is_previous_pokemon(event): return is_left_shoulder_front(event) or is_left_shoulder_back(event)
def is_next_pokemon(event): return is_right_shoulder_front(event) or is_right_shoulder_back(event)

load_controller_settings()
refresh_controllers()
