from constants import *
from func import *
from state import *
from save import *
from handle_event import *

def update():

    current_time = (
        pygame.time.get_ticks()
    )

    if (
        app.option_pkmn_animation
        and
        current_time
        - app.pkmn_animation_time
        > 500
    ):

        app.pkmn_animation_time = (
            current_time
        )

        for pokemon in get_loaded_pokemon():

            pokemon.animate_sprite()

    if app.state == LAN_HOST:

        update_LAN_HOST()

    elif app.state == LAN_JOIN:

        update_LAN_JOIN()

    elif app.state == ONLINE_HOST:

        update_ONLINE_HOST()

    elif app.state == ONLINE_JOIN:

        update_ONLINE_JOIN()

    elif app.state == TEAM_PREVIEW:

        update_TEAM_PREVIEW()

    elif app.state == BATTLE_START:

        update_BATTLE_START()

    elif (
        app.state
        == BATTLE_INTRO_PLAYERS_EXIT
    ):

        update_BATTLE_INTRO_PLAYERS_EXIT()

    elif (
        app.state
        == BATTLE_INTRO_POKEBALL_THROW
    ):

        update_BATTLE_INTRO_POKEBALL_THROW()

    elif (
        app.state
        == BATTLE_INTRO_POKEMON_APPEAR
    ):

        update_BATTLE_INTRO_POKEMON_APPEAR()

    elif app.state == BATTLE_PRE_TURN:

        update_BATTLE_PRE_TURN()

    elif app.state == TEAM_SELECT:

        update_TEAM_SELECT()

    elif app.state == BATTLE_END:

        update_BATTLE_END()

    elif app.state == PKMN_INFO:

        update_PKMN_INFO()

    elif app.state == SPECIES_EDIT:

        update_SPECIES_EDIT()

    elif app.state == OPTIONS_MUSIC:

        update_OPTIONS_MUSIC()

def update_battle_intro_player_ball():

    if not (
        app.BATTLE_INTRO_player_ball_released
    ):

        return False

    current_time = (
        pygame.time.get_ticks()
    )

    elapsed_time = (
        current_time
        - app.BATTLE_INTRO_player_ball_throw_start_time
    )

    progress = min(
        1.0,
        elapsed_time
        / NUM_BATTLE_INTRO_POKEBALL_THROW_DURATION
    )

    inverse_progress = (
        1.0
        - progress
    )

    start_x = (
        app.BATTLE_INTRO_player_ball_start_x
    )

    start_y = (
        app.BATTLE_INTRO_player_ball_start_y
    )

    end_x = (
        X_BATTLE_INTRO_PLAYER_BALL_END
    )

    end_y = (
        Y_BATTLE_INTRO_PLAYER_BALL_END
    )

    control_x = (
        (
            start_x
            + end_x
        )
        / 2
    )

    control_y = (
        Y_BATTLE_INTRO_PLAYER_BALL_CONTROL
    )

    app.BATTLE_INTRO_player_ball_x = (
        inverse_progress
        * inverse_progress
        * start_x
        +
        2
        * inverse_progress
        * progress
        * control_x
        +
        progress
        * progress
        * end_x
    )

    app.BATTLE_INTRO_player_ball_y = (
        inverse_progress
        * inverse_progress
        * start_y
        +
        2
        * inverse_progress
        * progress
        * control_y
        +
        progress
        * progress
        * end_y
    )

    app.BATTLE_INTRO_player_ball_rotation = (
        720
        * progress
    )

    return (
        progress
        >= 1.0
    )

def update_BATTLE_INTRO_POKEBALL_THROW():

    if (
        is_multiplayer_battle()
        and
        app.connection_socket
        is None
    ):

        handle_multiplayer_disconnect()

        return

    if is_multiplayer_battle():

        for packet in recv_packets():

            packet_type = (
                packet.get(
                    "type"
                )
            )

            if (
                packet_type
                == "DISCONNECT"
            ):

                handle_multiplayer_disconnect()

                return

    throw_complete = (
        update_battle_intro_player_ball()
    )

    if not throw_complete:

        return

    app.BATTLE_INTRO_player_pokemon_y = (
        Y_BATTLE_INTRO_PLAYER_POKEMON_START
    )

    app.BATTLE_INTRO_pokemon_appear_start_time = (
        pygame.time.get_ticks()
    )

    change_state(
        BATTLE_INTRO_POKEMON_APPEAR
    )

def update_BATTLE_INTRO_POKEMON_APPEAR():

    if (
        is_multiplayer_battle()
        and
        app.connection_socket
        is None
    ):

        handle_multiplayer_disconnect()

        return

    if is_multiplayer_battle():

        for packet in recv_packets():

            packet_type = (
                packet.get(
                    "type"
                )
            )

            if (
                packet_type
                == "DISCONNECT"
            ):

                handle_multiplayer_disconnect()

                return

    current_time = (
        pygame.time.get_ticks()
    )

    elapsed_time = (
        current_time
        - app.BATTLE_INTRO_pokemon_appear_start_time
    )

    progress = min(
        1.0,
        elapsed_time
        / NUM_BATTLE_INTRO_PLAYER_POKEMON_RISE_DURATION
    )

    app.BATTLE_INTRO_player_pokemon_y = (
        Y_BATTLE_INTRO_PLAYER_POKEMON_START
        +
        (
            Y_BATTLE_INTRO_PLAYER_POKEMON_END
            - Y_BATTLE_INTRO_PLAYER_POKEMON_START
        )
        * progress
    )

    if (
        progress
        < NUM_BATTLE_INTRO_OPPONENT_BALL_PARTIAL_PROGRESS
    ):

        app.BATTLE_INTRO_opponent_ball_row = (
            NUM_POKEBALL_CLOSED_ROW
        )

    elif (
        progress
        < NUM_BATTLE_INTRO_OPPONENT_BALL_OPEN_PROGRESS
    ):

        app.BATTLE_INTRO_opponent_ball_row = (
            NUM_POKEBALL_PARTIAL_ROW
        )

    else:

        app.BATTLE_INTRO_opponent_ball_row = (
            NUM_POKEBALL_OPEN_ROW
        )

    reveal_progress = max(
        0.0,
        min(
            1.0,
            (
                progress
                - NUM_BATTLE_INTRO_OPPONENT_BALL_OPEN_PROGRESS
            )
            /
            (
                1.0
                - NUM_BATTLE_INTRO_OPPONENT_BALL_OPEN_PROGRESS
            )
        )
    )

    app.BATTLE_INTRO_opponent_pokemon_alpha = int(
        255
        * reveal_progress
    )

    app.BATTLE_INTRO_opponent_ball_visible = (
        progress
        < 1.0
    )

    if progress < 1.0:

        return

    app.BATTLE_INTRO_player_pokemon_y = (
        Y_BATTLE_INTRO_PLAYER_POKEMON_END
    )

    app.BATTLE_INTRO_opponent_ball_row = (
        NUM_POKEBALL_OPEN_ROW
    )

    app.BATTLE_INTRO_opponent_pokemon_alpha = 255

    app.BATTLE_INTRO_opponent_ball_visible = False

    change_state(
        BATTLE_PRE_TURN
    )

def update_BATTLE_PRE_TURN():

    if (
        is_multiplayer_battle()
        and
        app.connection_socket
        is None
    ):

        handle_multiplayer_disconnect()

        return

    if is_multiplayer_battle():

        for packet in recv_packets():

            packet_type = (
                packet.get(
                    "type"
                )
            )

            if (
                packet_type
                == "DISCONNECT"
            ):

                handle_multiplayer_disconnect()

                return

    app.BATTLE_COMMAND_row = 0
    app.BATTLE_COMMAND_column = 0

    change_state(
        BATTLE_COMMAND
    )

def update_BATTLE_INTRO_PLAYERS_EXIT():

    if (
        is_multiplayer_battle()
        and
        app.connection_socket
        is None
    ):

        handle_multiplayer_disconnect()

        return

    if is_multiplayer_battle():

        for packet in recv_packets():

            packet_type = (
                packet.get(
                    "type"
                )
            )

            if (
                packet_type
                == "DISCONNECT"
            ):

                handle_multiplayer_disconnect()

                return

    current_time = (
        pygame.time.get_ticks()
    )

    elapsed_time = (
        current_time
        - app.BATTLE_INTRO_start_time
    )

    progress = min(
        1.0,
        elapsed_time
        / NUM_BATTLE_INTRO_PLAYERS_EXIT_DURATION
    )

    app.BATTLE_INTRO_player_x = (
        X_BATTLE_INTRO_PLAYER_START
        +
        (
            X_BATTLE_INTRO_PLAYER_END
            - X_BATTLE_INTRO_PLAYER_START
        )
        * progress
    )

    if progress < 0.30:

        app.BATTLE_INTRO_player_frame = 0

    elif progress < 0.60:

        app.BATTLE_INTRO_player_frame = 1

    else:

        app.BATTLE_INTRO_player_frame = 2

    if (
        not app.BATTLE_INTRO_player_ball_released
    ):

        app.BATTLE_INTRO_player_ball_x = (
            app.BATTLE_INTRO_player_x
            + 45
        )

        app.BATTLE_INTRO_player_ball_y = (
            Y_BATTLE_INTRO_PLAYER_START
            + 17
        )

        if (
            app.BATTLE_INTRO_player_frame
            == 2
        ):

            app.BATTLE_INTRO_player_ball_release_x = (
                app.BATTLE_INTRO_player_ball_x
            )

            app.BATTLE_INTRO_player_ball_release_y = (
                app.BATTLE_INTRO_player_ball_y
            )

            app.BATTLE_INTRO_player_ball_start_x = (
                app.BATTLE_INTRO_player_ball_x
            )

            app.BATTLE_INTRO_player_ball_start_y = (
                app.BATTLE_INTRO_player_ball_y
            )

            app.BATTLE_INTRO_player_ball_throw_start_time = (
                current_time
            )


            app.BATTLE_INTRO_player_ball_released = (
                True
            )

    update_battle_intro_player_ball()

    app.BATTLE_INTRO_opponent_x = (
        X_BATTLE_INTRO_OPPONENT_START
        +
        (
            X_BATTLE_INTRO_OPPONENT_END
            - X_BATTLE_INTRO_OPPONENT_START
        )
        * progress
    )

    if progress < 1.0:

        return

    app.BATTLE_INTRO_player_x = (
        X_BATTLE_INTRO_PLAYER_END
    )

    app.BATTLE_INTRO_opponent_x = (
        X_BATTLE_INTRO_OPPONENT_END
    )

    change_state(
        BATTLE_INTRO_POKEBALL_THROW
    )

def get_options_music_hold_direction():

    keys = (
        pygame.key.get_pressed()
    )

    if keys[
        pygame.K_UP
    ]:

        return -1

    if keys[
        pygame.K_DOWN
    ]:

        return 1

    if (
        pygame.joystick.get_count()
        == 0
    ):

        return 0

    joystick = (
        pygame.joystick.Joystick(
            0
        )
    )

    if not joystick.get_init():

        joystick.init()

    if (
        joystick.get_numaxes()
        > CONTROLLER_LEFT_STICK_Y_AXIS
    ):

        vertical_axis = (
            joystick.get_axis(
                CONTROLLER_LEFT_STICK_Y_AXIS
            )
        )

        if (
            vertical_axis
            < -STICK_PRESS_THRESHOLD
        ):

            return -1

        if (
            vertical_axis
            > STICK_PRESS_THRESHOLD
        ):

            return 1

    if (
        IS_LINUX
        and
        joystick.get_numhats()
        > 0
    ):

        hat_x, hat_y = (
            joystick.get_hat(
                0
            )
        )

        if hat_y > 0:

            return -1

        if hat_y < 0:

            return 1

    if IS_WINDOWS:

        if (
            joystick.get_numbuttons()
            > CONTROLLER_DPAD_UP
            and
            joystick.get_button(
                CONTROLLER_DPAD_UP
            )
        ):

            return -1

        if (
            joystick.get_numbuttons()
            > CONTROLLER_DPAD_DOWN
            and
            joystick.get_button(
                CONTROLLER_DPAD_DOWN
            )
        ):

            return 1

    return 0

def update_OPTIONS_MUSIC():

    direction = (
        get_options_music_hold_direction()
    )

    if direction == 0:

        reset_options_music_hold()

        return

    current_time = (
        pygame.time.get_ticks()
    )

    if (
        direction
        != app.OPTIONS_MUSIC_hold_direction
    ):

        app.OPTIONS_MUSIC_hold_direction = (
            direction
        )

        app.OPTIONS_MUSIC_hold_start_time = (
            current_time
        )

        app.OPTIONS_MUSIC_repeat_time = (
            current_time
        )

        return

    held_time = (
        current_time
        - app.OPTIONS_MUSIC_hold_start_time
    )

    since_last_repeat = (
        current_time
        - app.OPTIONS_MUSIC_repeat_time
    )

    if (
        held_time
        < NUM_MENU_HOLD_INITIAL_DELAY
        or
        since_last_repeat
        < NUM_MENU_HOLD_REPEAT_DELAY
    ):

        return

    move_options_music_selection(
        direction
    )

    app.OPTIONS_MUSIC_repeat_time = (
        current_time
    )


def update_battle_text():

    if (
        app.BATTLE_text_complete
    ):

        return

    current_time = (
        pygame.time.get_ticks()
    )

    elapsed_time = (
        current_time
        - app.BATTLE_text_last_time
    )

    if (
        elapsed_time
        < NUM_BATTLE_TEXT_CHARACTER_DELAY
    ):

        return

    character_count = max(
        1,
        elapsed_time
        // NUM_BATTLE_TEXT_CHARACTER_DELAY
    )

    app.BATTLE_text_visible_characters = min(
        len(
            app.BATTLE_text
        ),
        app.BATTLE_text_visible_characters
        + character_count
    )

    app.BATTLE_text_last_time = (
        current_time
    )

    if (
        app.BATTLE_text_visible_characters
        >= len(
            app.BATTLE_text
        )
    ):

        app.BATTLE_text_visible_characters = (
            len(
                app.BATTLE_text
            )
        )

        app.BATTLE_text_complete = (
            True
        )


def initialize_received_battle(
    background_index
):

    background_index = max(
        0,
        min(
            NUM_BATTLE_BACKGROUND_COUNT - 1,
            background_index
        )
    )

    app.BATTLE_background_index = (
        background_index
    )

    opponent_name, opponent_sprite = (
        get_battle_opponent_profile()
    )

    app.opponent_name = (
        opponent_name
    )

    app.opponent_sprite = (
        opponent_sprite
    )

    app.BATTLE_initialized = True

    start_battle_text(
        (
            f"{opponent_name}\n"
            "challenges you!"
        )
    )

def process_online_packets():

    packets = (
        recv_packets()
    )

    for packet in packets:

        print(
            (
                "ONLINE PACKET: "
                f"{packet}"
            ),
            flush=True
        )

        packet_type = (
            packet.get(
                "type"
            )
        )

        if (
            packet_type
            == "ROOM_CREATED"
        ):

            app.ONLINE_room_code = (
                packet.get(
                    "room_code",
                    ""
                )
            )

            app.ONLINE_status = (
                "WAITING FOR PLAYER"
            )

        elif (
            packet_type
            == "MATCH_FOUND"
        ):

            app.ONLINE_room_code = (
                packet.get(
                    "room_code",
                    app.ONLINE_room_code
                )
            )

            app.ONLINE_is_host = bool(
                packet.get(
                    "is_host",
                    False
                )
            )

            app.connection_is_host = (
                app.ONLINE_is_host
            )

            app.ONLINE_connected = True
            app.ONLINE_matched = True

            app.ONLINE_status = (
                "MATCH FOUND"
            )

            return "MATCH_FOUND"

        elif (
            packet_type
            == "ONLINE_ERROR"
        ):

            message = (
                packet.get(
                    "message",
                    "ONLINE ERROR"
                )
            )

            disconnect_multiplayer()

            app.ONLINE_error = (
                message
            )

            app.ONLINE_status = (
                "FAILED"
            )

            return "ERROR"

        elif (
            packet_type
            == "NETWORK_ERROR"
        ):

            message = (
                packet.get(
                    "message",
                    "NETWORK ERROR"
                )
            )

            disconnect_multiplayer()

            app.ONLINE_error = (
                message
            )

            app.ONLINE_status = (
                "FAILED"
            )

            return "ERROR"

        elif (
            packet_type
            == "DISCONNECT"
        ):

            disconnect_multiplayer()

            app.ONLINE_error = (
                "OTHER PLAYER DISCONNECTED"
            )

            app.ONLINE_status = (
                "DISCONNECTED"
            )

            return "DISCONNECT"

    return None


def update_ONLINE_HOST():

    if (
        app.connection_socket
        is None
    ):

        return

    result = (
        process_online_packets()
    )

    if (
        result
        == "MATCH_FOUND"
    ):

        print(
            "HOST ENTERING TEAM SELECT",
            flush=True
        )

        open_team_select(
            mode="BATTLE",
            return_state=ONLINE_MENU
        )

def update_ONLINE_JOIN():

    if (
        app.connection_socket
        is None
    ):

        return

    result = (
        process_online_packets()
    )

    if (
        result
        == "MATCH_FOUND"
    ):

        print(
            "JOINER ENTERING TEAM SELECT",
            flush=True
        )

        open_team_select(
            mode="BATTLE",
            return_state=ONLINE_MENU
        )

def get_species_edit_hold_direction():

    keys = (
        pygame.key.get_pressed()
    )

    if keys[
        pygame.K_LEFT
    ]:

        return "LEFT"

    if keys[
        pygame.K_RIGHT
    ]:

        return "RIGHT"

    if keys[
        pygame.K_UP
    ]:

        return "UP"

    if keys[
        pygame.K_DOWN
    ]:

        return "DOWN"

    if (
        pygame.joystick.get_count()
        == 0
    ):

        return None

    joystick = (
        pygame.joystick.Joystick(
            0
        )
    )

    if not joystick.get_init():

        joystick.init()

    if (
        joystick.get_numaxes()
        > CONTROLLER_LEFT_STICK_X_AXIS
    ):

        horizontal_axis = (
            joystick.get_axis(
                CONTROLLER_LEFT_STICK_X_AXIS
            )
        )

        if (
            horizontal_axis
            < -STICK_PRESS_THRESHOLD
        ):

            return "LEFT"

        if (
            horizontal_axis
            > STICK_PRESS_THRESHOLD
        ):

            return "RIGHT"

    if (
        joystick.get_numaxes()
        > CONTROLLER_LEFT_STICK_Y_AXIS
    ):

        vertical_axis = (
            joystick.get_axis(
                CONTROLLER_LEFT_STICK_Y_AXIS
            )
        )

        if (
            vertical_axis
            < -STICK_PRESS_THRESHOLD
        ):

            return "UP"

        if (
            vertical_axis
            > STICK_PRESS_THRESHOLD
        ):

            return "DOWN"

    if IS_WINDOWS:

        if (
            joystick.get_numbuttons()
            > CONTROLLER_DPAD_LEFT
            and
            joystick.get_button(
                CONTROLLER_DPAD_LEFT
            )
        ):

            return "LEFT"

        if (
            joystick.get_numbuttons()
            > CONTROLLER_DPAD_RIGHT
            and
            joystick.get_button(
                CONTROLLER_DPAD_RIGHT
            )
        ):

            return "RIGHT"

        if (
            joystick.get_numbuttons()
            > CONTROLLER_DPAD_UP
            and
            joystick.get_button(
                CONTROLLER_DPAD_UP
            )
        ):

            return "UP"

        if (
            joystick.get_numbuttons()
            > CONTROLLER_DPAD_DOWN
            and
            joystick.get_button(
                CONTROLLER_DPAD_DOWN
            )
        ):

            return "DOWN"

    elif IS_LINUX:

        if (
            joystick.get_numhats()
            > 0
        ):

            hat_x, hat_y = (
                joystick.get_hat(
                    0
                )
            )

            if hat_x < 0:

                return "LEFT"

            if hat_x > 0:

                return "RIGHT"

            if hat_y > 0:

                return "UP"

            if hat_y < 0:

                return "DOWN"

    return None

def update_SPECIES_EDIT():

    if (
        app.SPECIES_EDIT_dex_mode
    ):

        reset_species_edit_hold()

        return

    direction = (
        get_species_edit_hold_direction()
    )

    if direction is None:

        reset_species_edit_hold()

        return

    current_time = (
        pygame.time.get_ticks()
    )

    if (
        direction
        != app.SPECIES_EDIT_hold_direction
    ):

        app.SPECIES_EDIT_hold_direction = (
            direction
        )

        app.SPECIES_EDIT_hold_start_time = (
            current_time
        )

        app.SPECIES_EDIT_repeat_time = (
            current_time
        )

        return

    initial_delay = 350
    repeat_delay = 80

    held_time = (
        current_time
        - app.SPECIES_EDIT_hold_start_time
    )

    since_last_repeat = (
        current_time
        - app.SPECIES_EDIT_repeat_time
    )

    if (
        held_time
        < initial_delay
        or
        since_last_repeat
        < repeat_delay
    ):

        return

    moved = (
        move_species_edit_selection(
            direction
        )
    )

    app.SPECIES_EDIT_repeat_time = (
        current_time
    )

    if not moved:

        return

def get_pkmn_info_ev_hold_direction():

    keys = pygame.key.get_pressed()

    if keys[
        pygame.K_LEFT
    ]:

        return -1

    if keys[
        pygame.K_RIGHT
    ]:

        return 1

    if (
        pygame.joystick.get_count()
        == 0
    ):

        return 0

    joystick = (
        pygame.joystick.Joystick(
            0
        )
    )

    if not joystick.get_init():

        joystick.init()

    if (
        joystick.get_numaxes()
        > 0
    ):

        horizontal_axis = (
            joystick.get_axis(
                0
            )
        )

        if horizontal_axis < -0.8:

            return -1

        if horizontal_axis > 0.8:

            return 1

    if IS_WINDOWS:

        if (
            joystick.get_numbuttons()
            > CONTROLLER_DPAD_LEFT
            and
            joystick.get_button(
                CONTROLLER_DPAD_LEFT
            )
        ):

            return -1

        if (
            joystick.get_numbuttons()
            > CONTROLLER_DPAD_RIGHT
            and
            joystick.get_button(
                CONTROLLER_DPAD_RIGHT
            )
        ):

            return 1

    elif IS_LINUX:

        if (
            joystick.get_numhats()
            > 0
        ):

            hat_x, hat_y = (
                joystick.get_hat(
                    0
                )
            )

            if hat_x < 0:

                return -1

            if hat_x > 0:

                return 1

    return 0


def reset_pkmn_info_ev_hold():

    app.PKMN_INFO_ev_hold_direction = 0
    app.PKMN_INFO_ev_hold_start_time = 0
    app.PKMN_INFO_ev_repeat_time = 0


def update_PKMN_INFO():

    if (
        app.connection_socket
        is not None
    ):

        for packet in recv_packets():

            if (
                packet["type"]
                == "DISCONNECT"
            ):

                disconnect()

                change_state(
                    LAUNCHER_MENU
                )

                return

    if (
        not app.PKMN_INFO_editable
        or
        app.PKMN_INFO_mode
        != "STATS"
    ):

        reset_pkmn_info_ev_hold()

        return

    is_level_selected = (
        app.PKMN_INFO_stats_index
        == 2
    )

    is_ev_selected = (
        3
        <= app.PKMN_INFO_stats_index
        <= 8
    )

    if (
        not is_level_selected
        and
        not is_ev_selected
    ):

        reset_pkmn_info_ev_hold()

        return

    direction = (
        get_pkmn_info_ev_hold_direction()
    )

    if direction == 0:

        reset_pkmn_info_ev_hold()

        return

    current_time = (
        pygame.time.get_ticks()
    )

    if (
        direction
        != app.PKMN_INFO_ev_hold_direction
    ):

        app.PKMN_INFO_ev_hold_direction = (
            direction
        )

        app.PKMN_INFO_ev_hold_start_time = (
            current_time
        )

        app.PKMN_INFO_ev_repeat_time = (
            current_time
        )

        return

    initial_delay = 350
    repeat_delay = 70

    held_time = (
        current_time
        - app.PKMN_INFO_ev_hold_start_time
    )

    since_last_repeat = (
        current_time
        - app.PKMN_INFO_ev_repeat_time
    )

    if (
        held_time
        < initial_delay
        or
        since_last_repeat
        < repeat_delay
    ):

        return

    if is_level_selected:

        adjust_pkmn_info_level(
            direction
        )

    elif is_ev_selected:

        app.PKMN_INFO_ev_index = (
            app.PKMN_INFO_stats_index
            - 3
        )

        adjust_pkmn_info_ev(
            direction
        )

    app.PKMN_INFO_ev_repeat_time = (
        current_time
    )

def update_BATTLE_END():
    if is_multiplayer_battle():
        return
    if (
        app.game_mode
        == "ENDLESS"
    ):
        if random.choice(
            [True, False]
        ):

            app.endless_wins += 1

            save_endless_record(
                app.endless_wins
            )

            start_next_endless_battle()

            app.player_lead = None

            change_state(
                TEAM_PREVIEW
            )

        else:

            app.endless_active = False

            app.endless_wins = 0

            change_state(
                SINGLE_MENU
            )

        return

    if (
        app.game_mode
        == "TOURNAMENT"
    ):

        if random.choice(
            [True, False]
        ):

            app.tournament_round += 1
            app.player_lead = None

            if (
                app.tournament_round
                == 1
            ):

                app.tournament_semifinals = [

                    "PLAYER",

                    random.choice(
                        [
                            app.tournament_quarterfinals[2],
                            app.tournament_quarterfinals[3]
                        ]
                    ),

                    random.choice(
                        [
                            app.tournament_quarterfinals[4],
                            app.tournament_quarterfinals[5]
                        ]
                    ),

                    random.choice(
                        [
                            app.tournament_quarterfinals[6],
                            app.tournament_quarterfinals[7]
                        ]
                    )

                ]

            elif (
                app.tournament_round
                == 2
            ):

                app.tournament_finals = [

                    "PLAYER",

                    random.choice(
                        [
                            app.tournament_semifinals[2],
                            app.tournament_semifinals[3]
                        ]
                    )

                ]

            elif (
                app.tournament_round
                >= 3
            ):

                    save_title()

                    app.tournament_active = False

                    change_state(
                        SINGLE_MENU
                    )

                    return

            change_state(
                SINGLE_BRACKET
            )

        else:

            app.tournament_active = False

            change_state(
                SINGLE_MENU
            )

        return

    if (
        app.game_mode
        == "DEFEND_GYM"
    ):

        if random.choice(
            [True, False]
        ):

            gym_progress = (
                ensure_gym_progress()
            )

            gym_progress[
                app.SINGLE_DEFEND_GYM_selected_type
            ][
                app.selected_SINGLE_DEFEND_GYM_trainer_index
            ] = True

            save_gym_progress(
                gym_progress
            )

        app.player_lead = None

        change_state(
            SINGLE_DEFEND_GYM
        )

        return

    if (
        app.single_battle_mode
        == "TRAINER"
        and
        app.selected_trainer_data
        is not None
    ):
        trainer_name = (
            app.selected_trainer_data[
                "name"
            ]
        )
        if (
            trainer_name
            not in
            get_trainer_defeats()
        ):
            save_trainer_defeat(
                trainer_name
            )
    app.restore_single_menu_trainer = True
    change_state(
        SINGLE_MENU_TRAINER
    )

def update_TEAM_SELECT():

    if (
        app.connection_socket
        is None
    ):

        return

    if (
        app.player_team
        is not None
        and
        not app.TEAM_SELECT_team_sent
    ):

        team_data = [

            pokemon.to_dict()

            for pokemon
            in app.player_team

        ]

        sent = (
            send_packet(
                {
                    "type": "TEAM",
                    "team": team_data,
                    "player_name": (
                        app.player_name
                    ),
                    "player_sprite": (
                        app.player_sprite
                    )
                }
            )
        )

        if sent:

            app.TEAM_SELECT_team_sent = (
                True
            )

    for packet in recv_packets():

        packet_type = (
            packet.get(
                "type"
            )
        )

        if packet_type == "TEAM":

            team_data = (
                packet.get(
                    "team"
                )
            )

            if team_data is None:

                team_data = (
                    packet.get(
                        "data",
                        []
                    )
                )

            app.TEAM_SELECT_opponent_team = [

                Pokemon.from_dict(
                    pokemon_data
                )

                for pokemon_data
                in team_data

            ]

            app.opponent_name = str(
                packet.get(
                    "player_name",
                    "OPPONENT"
                )
            )

            try:

                app.opponent_sprite = int(
                    packet.get(
                        "player_sprite",
                        0
                    )
                )

            except (
                TypeError,
                ValueError
            ):

                app.opponent_sprite = 0

        elif (
            packet_type
            == "DISCONNECT"
        ):

            handle_multiplayer_disconnect()

            return

    if (
        app.connection_socket
        is not None
        and
        app.player_team
        is not None
        and
        app.TEAM_SELECT_opponent_team
        is not None
    ):

        change_state(
            TEAM_PREVIEW
        )


def update_TEAM_PREVIEW():

    if (
        app.connection_socket
        is None
    ):

        return

    if (
        app.player_lead
        is not None
        and
        not app.TEAM_PREVIEW_ready_sent
    ):

        sent = (
            send_packet(
                {
                    "type": "LEAD",
                    "data": (
                        app.player_lead
                    )
                }
            )
        )

        if sent:

            app.TEAM_PREVIEW_ready_sent = (
                True
            )

    for packet in recv_packets():

        packet_type = (
            packet.get(
                "type"
            )
        )

        if packet_type == "LEAD":

            try:

                opponent_lead = int(
                    packet.get(
                        "data",
                        0
                    )
                )

            except (
                TypeError,
                ValueError
            ):

                opponent_lead = 0

            opponent_team_size = len(
                app.opponent_team
                or []
            )

            if opponent_team_size > 0:

                opponent_lead = max(
                    0,
                    min(
                        opponent_team_size - 1,
                        opponent_lead
                    )
                )

            else:

                opponent_lead = 0

            app.opponent_lead = (
                opponent_lead
            )

            app.TEAM_PREVIEW_opponent_ready = (
                True
            )

        elif (
            packet_type
            == "DISCONNECT"
        ):

            handle_multiplayer_disconnect()

            return

    if (
        app.player_lead
        is not None
        and
        app.TEAM_PREVIEW_opponent_ready
    ):

        change_state(
            BATTLE_START
        )

def update_LAN_JOIN():

    if (
        app.LAN_JOIN_discovery_socket
        is not None
    ):

        try:

            data, address = (
                app.LAN_JOIN_discovery_socket.recvfrom(
                    1024
                )
            )

            app.LAN_JOIN_discovered_host_ip = (
                address[0]
            )

        except (
            BlockingIOError,
            OSError
        ):

            pass

    if (
        app.LAN_JOIN_discovered_host_ip
        is None
        or
        app.LAN_JOIN_connected
    ):

        return

    try:

        app.LAN_JOIN_client_socket = (
            connect_to_server(
                app.LAN_JOIN_discovered_host_ip
            )
        )

        app.LAN_JOIN_connected = True
        app.LAN_JOIN_is_host = False

        app.connection_socket = (
            app.LAN_JOIN_client_socket
        )

        app.connection_is_host = False
        app.connection_buffer = ""

        app.multiplayer_transport = (
            "LAN"
        )

        open_team_select(
            mode="BATTLE",
            return_state=LAN_HOST_JOIN
        )

    except OSError:

        pass

def update_LAN_HOST():

    current_time = (
        pygame.time.get_ticks()
    )

    if (
        current_time
        - app.LAN_HOST_last_broadcast_time
        > 1000
    ):

        broadcast_host()

        app.LAN_HOST_last_broadcast_time = (
            current_time
        )

    if app.LAN_HOST_connected:
        return

    try:

        (
            app.LAN_HOST_client_socket,
            address
        ) = (
            app.LAN_HOST_server_socket.accept()
        )

        app.LAN_HOST_client_socket.setblocking(
            False
        )

        app.LAN_HOST_connected = True
        app.LAN_HOST_is_host = True

        app.connection_socket = (
            app.LAN_HOST_client_socket
        )

        app.connection_is_host = True
        app.connection_buffer = ""

        app.multiplayer_transport = (
            "LAN"
        )

        open_team_select(
            mode="BATTLE",
            return_state=LAN_HOST_JOIN
        )

    except (
        BlockingIOError,
        OSError
    ):

        pass

def update_BATTLE_START():

    if (
        not is_multiplayer_battle()
    ):

        if app.BATTLE_initialized:

            update_battle_text()

        return

    if (
        app.connection_socket
        is None
    ):

        handle_multiplayer_disconnect()

        return

    if (
        is_battle_authority()
        and
        not app.BATTLE_init_sent
    ):

        background_index = (
            random.randrange(
                NUM_BATTLE_BACKGROUND_COUNT
            )
        )

        sent = (
            send_packet(
                {
                    "type": "BATTLE_INIT",
                    "background_index": (
                        background_index
                    )
                }
            )
        )

        if sent:

            app.BATTLE_init_sent = (
                True
            )

            initialize_received_battle(
                background_index
            )

    for packet in recv_packets():

        packet_type = (
            packet.get(
                "type"
            )
        )

        if (
            packet_type
            == "BATTLE_INIT"
        ):

            try:

                background_index = int(
                    packet.get(
                        "background_index",
                        0
                    )
                )

            except (
                TypeError,
                ValueError
            ):

                background_index = 0

            initialize_received_battle(
                background_index
            )

        elif (
            packet_type
            == "BATTLE_ADVANCE_REQUEST"
        ):

            if not is_battle_authority():

                continue

            send_packet(
                {
                    "type": "BATTLE_ADVANCE"
                }
            )

            change_state(
                BATTLE_INTRO_PLAYERS_EXIT
            )

            return

        elif (
            packet_type
            == "BATTLE_ADVANCE"
        ):

            change_state(
                BATTLE_INTRO_PLAYERS_EXIT
            )

            return

        elif (
            packet_type
            == "DISCONNECT"
        ):

            handle_multiplayer_disconnect()

            return

    if (
        app.BATTLE_initialized
    ):

        update_battle_text()