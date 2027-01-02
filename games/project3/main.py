import pygame
import os

from constants import *
from update import *
from handle_event import *
from draw import *
from font import *
from save import *

def main():

    #
    # Ask SDL to center ordinary windowed display modes.
    # This must be set before the first display is created.
    #

    os.environ[
        "SDL_VIDEO_CENTERED"
    ] = "1"

    pygame.init()

    pygame.mixer.init()

    pygame.mixer.music.set_endevent(
        NUM_MUSIC_END_EVENT
    )

    display_info = (
        pygame.display.Info()
    )

    desktop_width = (
        display_info.current_w
    )

    desktop_height = (
        display_info.current_h
    )

    #
    # Build every integer window scale that comfortably fits
    # inside the desktop. Start at 3x because 1x and 2x are
    # unnecessarily small for normal desktop use.
    #

    maximum_window_scale = min(
        desktop_width
        // W_SCREEN_LOGICAL,
        desktop_height
        // H_SCREEN_LOGICAL
    )

    window_scales = [
        scale
        for scale
        in range(
            3,
            maximum_window_scale + 1
        )
        if (
            W_SCREEN_LOGICAL
            * scale
            <= desktop_width
            and
            H_SCREEN_LOGICAL
            * scale
            <= desktop_height
        )
    ]

    if len(
        window_scales
    ) == 0:

        fallback_scale = max(
            1,
            min(
                desktop_width
                // W_SCREEN_LOGICAL,
                desktop_height
                // H_SCREEN_LOGICAL
            )
        )

        window_scales = [
            fallback_scale
        ]

    display_modes = [
        {
            "fullscreen": False,
            "scale": scale
        }
        for scale
        in window_scales
    ]

    display_modes.append(
        {
            "fullscreen": True,
            "scale": None
        }
    )

    #
    # Begin in fullscreen mode.
    #

    display_mode_index = (
        len(
            display_modes
        ) - 1
    )

    current_display_mode = (
        display_modes[
            display_mode_index
        ]
    )

    if current_display_mode[
        "fullscreen"
    ]:

        screen_width = (
            desktop_width
        )

        screen_height = (
            desktop_height
        )

        screen = (
            pygame.display.set_mode(
                (
                    screen_width,
                    screen_height
                ),
                pygame.NOFRAME
            )
        )

    else:

        window_scale = (
            current_display_mode[
                "scale"
            ]
        )

        screen_width = (
            W_SCREEN_LOGICAL
            * window_scale
        )

        screen_height = (
            H_SCREEN_LOGICAL
            * window_scale
        )

        screen = (
            pygame.display.set_mode(
                (
                    screen_width,
                    screen_height
                )
            )
        )

    game_scale = min(
        screen_width
        / W_SCREEN_LOGICAL,
        screen_height
        / H_SCREEN_LOGICAL
    )

    game_width = int(
        W_SCREEN_LOGICAL
        * game_scale
    )

    game_height = int(
        H_SCREEN_LOGICAL
        * game_scale
    )

    offset_x = (
        screen_width
        - game_width
    ) // 2

    offset_y = (
        screen_height
        - game_height
    ) // 2

    app.screen = (
        pygame.Surface(
            (
                W_SCREEN_LOGICAL,
                H_SCREEN_LOGICAL
            )
        )
    )

    init_draw()

    player_data = (
        load_player()
    )

    app.player_name = (
        player_data[
            "player_name"
        ]
    )

    app.player_sprite = (
        player_data[
            "player_sprite"
        ]
    )

    options_data = (
        load_options()
    )

    app.option_omniscient = (
        options_data[
            "omniscient"
        ]
    )

    app.option_pkmn_animation = (
        options_data[
            "pkmn_animation"
        ]
    )

    app.option_fanart = (
        options_data[
            "fanart"
        ]
    )

    app.option_music_shuffle = (
        options_data[
            "music_shuffle"
        ]
    )

    app.option_mute = (
        options_data[
            "mute"
        ]
    )

    app.option_level = (
        options_data[
            "level"
        ]
    )

    app.option_level_npc = (
        options_data[
            "level_npc"
        ]
    )

    app.teams_data = (
        load_teams()[
            "teams"
        ]
    )
    generate_test_teams()

    app.muted = bool(
        app.option_mute
    )

    if app.muted:

        pygame.mixer.music.set_volume(
            0.0
        )

    else:

        pygame.mixer.music.set_volume(
            1.0
        )

    app.music_data = (
        load_music_data()
    )

    play_random_menu_music()

    pygame.display.set_caption(
        TEXT_WINDOW_TITLE
    )

    clock = (
        pygame.time.Clock()
    )

    app.state = (
        LAUNCHER_MENU
    )

    app.font0 = (
        Font(
            "font_menu.png",
            glyph_w=6,
            glyph_h=13,
            scale=1,
            spacing=6
        )
    )

    running = True

    while running:

        for event in pygame.event.get():

            #
            # Controls binding capture takes priority
            # over all normal game shortcuts.
            #
            # Home, Plus, Minus, stick buttons, and
            # other inputs must be captured without
            # triggering their usual actions.
            #

            if (
                app.state == OPTIONS
                and app.OPTIONS_controls_open
                and app.OPTIONS_controls_capture
            ):

                if event.type == pygame.QUIT:

                    disconnect()
                    running = False

                else:

                    handle_event(event)

                continue

            if (
                app.state
                == KEYBOARD
            ):

                if (
                    event.type
                    == pygame.QUIT
                ):

                    disconnect()

                    running = False

                else:

                    handle_event(
                        event
                    )

                continue

            if is_quit(
                event
            ):

                if (
                    app.connection_socket
                    is not None
                ):

                    send_packet(
                        {
                            "type": (
                                "DISCONNECT"
                            )
                        }
                    )

                disconnect()

                running = False

                continue

            #
            # Backtick cycles through all available integer
            # window sizes, then fullscreen.
            #

            if is_window_toggle(event):

                display_mode_index = (
                    display_mode_index
                    + 1
                ) % len(
                    display_modes
                )

                current_display_mode = (
                    display_modes[
                        display_mode_index
                    ]
                )

                if current_display_mode[
                    "fullscreen"
                ]:

                    screen_width = (
                        desktop_width
                    )

                    screen_height = (
                        desktop_height
                    )

                    screen = (
                        pygame.display.set_mode(
                            (
                                screen_width,
                                screen_height
                            ),
                            pygame.NOFRAME
                        )
                    )

                else:

                    window_scale = (
                        current_display_mode[
                            "scale"
                        ]
                    )

                    screen_width = (
                        W_SCREEN_LOGICAL
                        * window_scale
                    )

                    screen_height = (
                        H_SCREEN_LOGICAL
                        * window_scale
                    )

                    #
                    # Reapply the centering hint before creating
                    # the new windowed display mode.
                    #

                    os.environ[
                        "SDL_VIDEO_CENTERED"
                    ] = "1"

                    screen = (
                        pygame.display.set_mode(
                            (
                                screen_width,
                                screen_height
                            )
                        )
                    )

                game_scale = min(
                    screen_width
                    / W_SCREEN_LOGICAL,
                    screen_height
                    / H_SCREEN_LOGICAL
                )

                game_width = int(
                    W_SCREEN_LOGICAL
                    * game_scale
                )

                game_height = int(
                    H_SCREEN_LOGICAL
                    * game_scale
                )

                offset_x = (
                    screen_width
                    - game_width
                ) // 2

                offset_y = (
                    screen_height
                    - game_height
                ) // 2

                continue

            if is_mute_toggle(
                event
            ):

                app.muted = (
                    not app.muted
                )

                if app.muted:

                    pygame.mixer.music.set_volume(
                        0.0
                    )

                else:

                    pygame.mixer.music.set_volume(
                        1.0
                    )

                continue

            if is_skip_song(
                event
            ):

                if (
                    app.current_music_mode
                    == "MENU"
                ):

                    play_random_menu_music()

                elif (
                    app.current_music_mode
                    == "BATTLE"
                ):

                    play_random_battle_music()

                continue

            if (
                event.type
                == NUM_MUSIC_END_EVENT
            ):

                if (
                    app.option_music_shuffle
                ):

                    if (
                        app.current_music_mode
                        == "MENU"
                    ):

                        play_random_menu_music()

                    elif (
                        app.current_music_mode
                        == "BATTLE"
                    ):

                        play_random_battle_music()

                continue

            handle_event(
                event
            )

        update()

        app.screen.fill(
            COLOR_BLUE
        )

        draw()

        screen.fill(
            COLOR_BLACK
        )

        screen_game_scaled = (
            pygame.transform.scale(
                app.screen,
                (
                    game_width,
                    game_height
                )
            )
        )

        screen.blit(
            screen_game_scaled,
            (
                offset_x,
                offset_y
            )
        )

        pygame.display.flip()

        clock.tick(
            NUM_TARGET_FPS
        )

    pygame.key.stop_text_input()

    pygame.quit()

if __name__ == "__main__":
    main()