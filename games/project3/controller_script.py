import pygame

pygame.init()
pygame.joystick.init()

for index in range(pygame.joystick.get_count()):
    controller = pygame.joystick.Joystick(index)
    controller.init()

    print("Name:", controller.get_name())
    print("GUID:", controller.get_guid())
    print("Buttons:", controller.get_numbuttons())
    print("Axes:", controller.get_numaxes())
    print("Hats:", controller.get_numhats())

pygame.quit()