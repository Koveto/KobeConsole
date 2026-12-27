import pygame

pygame.init()
pygame.joystick.init()

screen = pygame.display.set_mode((640, 480))
pygame.display.set_caption("Controller Diagnostic")

font = pygame.font.Font(None, 24)
clock = pygame.time.Clock()

try:
    from pygame._sdl2 import controller
    controller.init()
    sdl_available = True
except (ImportError, pygame.error):
    controller = None
    sdl_available = False

running = True

while running:

    for event in pygame.event.get():

        if event.type == pygame.QUIT:
            running = False

        elif event.type == pygame.KEYDOWN:
            if event.key == pygame.K_ESCAPE:
                running = False

        elif event.type == pygame.JOYDEVICEADDED:
            print("Connected:", event.device_index)

        elif event.type == pygame.JOYDEVICEREMOVED:
            print("Disconnected:", event.instance_id)

        elif event.type == pygame.JOYBUTTONDOWN:
            print("Button:", event.button)

        elif event.type == pygame.JOYHATMOTION:
            print("D-pad/Hat:", event.hat, event.value)

        elif event.type == pygame.JOYAXISMOTION:
            if abs(event.value) > 0.8:
                print("Axis:", event.axis, round(event.value, 2))

    screen.fill((25, 30, 40))

    lines = [
        f"Pygame: {pygame.version.ver}",
        f"SDL: {pygame.get_sdl_version()}",
        f"Controllers detected: {pygame.joystick.get_count()}",
        f"SDL controller API: {sdl_available}",
        ""
    ]

    for index in range(pygame.joystick.get_count()):

        joystick = pygame.joystick.Joystick(index)

        if not joystick.get_init():
            joystick.init()

        supported = False

        if sdl_available:
            supported = controller.is_controller(index)

        lines.extend([
            f"Device {index}: {joystick.get_name()}",
            f"GUID: {joystick.get_guid()}",
            f"SDL mapped: {supported}",
            (
                f"Buttons: {joystick.get_numbuttons()} "
                f"Axes: {joystick.get_numaxes()} "
                f"Hats: {joystick.get_numhats()}"
            ),
            ""
        ])

    for index, line in enumerate(lines):

        text = font.render(
            line,
            True,
            (255, 255, 255)
        )

        screen.blit(
            text,
            (15, 15 + index * 25)
        )

    pygame.display.flip()
    clock.tick(30)

pygame.quit()