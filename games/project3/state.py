from constants import *
from func import *
from pkmn import *
from save import *

BATTLE_MUSIC_STATES = (
    BATTLE_START,
    BATTLE_INTRO_PLAYERS_EXIT,
    BATTLE_INTRO_POKEBALL_THROW,
    BATTLE_INTRO_POKEMON_APPEAR,
    BATTLE_PRE_TURN,
    BATTLE_COMMAND,
    BATTLE_MOVE_SELECT,
    BATTLE_POKEMON_SELECT,
    BATTLE_INFO_SELECT,
    BATTLE_CALCULATOR_SELECT,
    BATTLE_AI_SELECT_ACTION,
    BATTLE_END
)

MENU_MUSIC_STATES = (
    LAUNCHER_MENU,
    LAN_HOST_JOIN,
    LAN_HOST,
    LAN_JOIN,
    TEAM_PREVIEW,
    TEAM_SELECT,
    OPTIONS,
    KEYBOARD,
    OPTIONS_MUSIC,
    SINGLE_MENU,
    SINGLE_MENU_TRAINER,
    SINGLE_BRACKET,
    SINGLE_DEFEND_GYM,
    DAMAGE_CALCULATOR,
    PKMN_INFO,
    SPECIES_EDIT,
    ONLINE_MENU,
    ONLINE_HOST,
    ONLINE_JOIN
)


def update_music_for_state_change(
    old_state,
    new_state
):

    old_is_battle = (
        old_state
        in BATTLE_MUSIC_STATES
    )

    new_is_battle = (
        new_state
        in BATTLE_MUSIC_STATES
    )

    battle_info_transition = (
        (
            old_state
            == BATTLE_INFO_SELECT
            and
            new_state
            == PKMN_INFO
        )
        or
        (
            old_state
            == PKMN_INFO
            and
            new_state
            == BATTLE_INFO_SELECT
        )
    )

    battle_calculator_transition = (
        app.DAMAGE_CALCULATOR_battle_mode
        and
        (
            (
                old_state
                in (
                    BATTLE_COMMAND,
                    BATTLE_CALCULATOR_SELECT
                )
                and
                new_state
                == DAMAGE_CALCULATOR
            )
            or
            (
                old_state
                == DAMAGE_CALCULATOR
                and
                new_state
                in (
                    BATTLE_COMMAND,
                    BATTLE_CALCULATOR_SELECT
                )
            )
            or
            (
                old_state
                == DAMAGE_CALCULATOR
                and
                new_state
                == PKMN_INFO
            )
            or
            (
                old_state
                == PKMN_INFO
                and
                new_state
                == DAMAGE_CALCULATOR
            )
        )
    )

    if (
        battle_info_transition
        or
        battle_calculator_transition
    ):

        return

    if (
        new_state
        == BATTLE_START
        and
        not old_is_battle
    ):

        play_random_battle_music()

        return

    if (
        old_is_battle
        and
        not new_is_battle
        and
        new_state
        in MENU_MUSIC_STATES
    ):

        play_random_menu_music()


def open_battle_damage_calculator():

    player_team = (
        app.player_team
        or []
    )

    opponent_team = (
        app.opponent_team
        or []
    )

    player_lead = (
        app.player_lead
    )

    if player_lead is None:

        player_lead = 0

    opponent_lead = (
        app.opponent_lead
    )

    if opponent_lead is None:

        opponent_lead = 0

    if not (
        0
        <= player_lead
        < len(
            player_team
        )
    ):

        return False

    if not (
        0
        <= opponent_lead
        < len(
            opponent_team
        )
    ):

        return False

    app.DAMAGE_CALCULATOR_attacker = (
        Pokemon.from_pokemon(
            player_team[
                player_lead
            ]
        )
    )

    app.DAMAGE_CALCULATOR_defender = (
        Pokemon.from_pokemon(
            opponent_team[
                opponent_lead
            ]
        )
    )

    app.DAMAGE_CALCULATOR_index = 0
    app.DAMAGE_CALCULATOR_column = 1

    app.DAMAGE_CALCULATOR_battle_mode = True

    app.DAMAGE_CALCULATOR_return_state = (
        BATTLE_COMMAND
    )

    change_state(
        DAMAGE_CALCULATOR
    )

    return True

def handle_multiplayer_disconnect():

    disconnect()

    change_state(
        LAUNCHER_MENU
    )

def start_battle_text(
    text
):

    app.BATTLE_text = str(
        text
    )

    app.BATTLE_text_visible_characters = 0

    app.BATTLE_text_last_time = (
        pygame.time.get_ticks()
    )

    app.BATTLE_text_complete = (
        len(
            app.BATTLE_text
        )
        == 0
    )


def initialize_battle_start(
    old_state
):

    app.BATTLE_initialized = False
    app.BATTLE_init_sent = False

    app.BATTLE_background_index = None

    app.BATTLE_advance_requested = False

    app.BATTLE_text = ""
    app.BATTLE_text_visible_characters = 0
    app.BATTLE_text_last_time = 0
    app.BATTLE_text_complete = False

    app.BATTLE_player_pending_action = None
    app.BATTLE_opponent_pending_action = None

    opponent_name, opponent_sprite = (
        get_battle_opponent_profile()
    )

    app.opponent_name = (
        opponent_name
    )

    app.opponent_sprite = (
        opponent_sprite
    )

    if (
        not is_multiplayer_battle()
    ):

        app.BATTLE_background_index = (
            random.randrange(
                NUM_BATTLE_BACKGROUND_COUNT
            )
        )

        app.BATTLE_initialized = True

        start_battle_text(
            (
                f"{opponent_name}\n"
                "challenges you!"
            )
        )

def initialize_online_menu():

    app.ONLINE_MENU_index = 0

    app.ONLINE_error = None
    app.ONLINE_status = None

    app.ONLINE_JOIN_entering_code = False
    app.ONLINE_JOIN_connect_requested = False

    app.ONLINE_join_code = ""


def initialize_online_host(
    old_state
):

    if (
        old_state
        != ONLINE_MENU
    ):

        return

    app.ONLINE_error = None
    app.ONLINE_status = (
        "CONNECTING"
    )

    app.ONLINE_room_code = ""
    app.ONLINE_matched = False
    app.ONLINE_is_host = True

    created = (
        create_online_room()
    )

    if not created:

        app.ONLINE_status = (
            "FAILED"
        )


def initialize_online_join(
    old_state
):

    app.ONLINE_error = None
    app.ONLINE_matched = False
    app.ONLINE_is_host = False

    if (
        old_state
        == ONLINE_MENU
    ):

        app.ONLINE_join_code = ""
        app.ONLINE_JOIN_entering_code = False
        app.ONLINE_JOIN_connect_requested = False
        app.ONLINE_status = (
            "ENTER ROOM CODE"
        )

        return

    if (
        old_state
        == KEYBOARD
        and
        app.ONLINE_JOIN_connect_requested
    ):

        app.ONLINE_JOIN_connect_requested = False
        app.ONLINE_JOIN_entering_code = False

        app.ONLINE_status = (
            "CONNECTING"
        )

        joined = (
            join_online_room(
                app.ONLINE_join_code
            )
        )

        if not joined:

            app.ONLINE_status = (
                "FAILED"
            )

def close_species_edit():

    return_state = (
        app.SPECIES_EDIT_return_state
    )

    app.SPECIES_EDIT_preview_pokemon = []

    app.SPECIES_EDIT_pokemon = None
    app.SPECIES_EDIT_return_state = None

    app.SPECIES_EDIT_dex_mode = False
    app.SPECIES_EDIT_error = None

    reset_species_edit_hold()

    if return_state is None:

        return_state = (
            PKMN_INFO
        )

    change_state(
        return_state
    )

def reset_species_edit_hold():

    app.SPECIES_EDIT_hold_direction = None
    app.SPECIES_EDIT_hold_start_time = 0
    app.SPECIES_EDIT_repeat_time = 0

def rebuild_species_edit_preview():

    app.SPECIES_EDIT_preview_pokemon = []

    species_list = (
        app.SPECIES_EDIT_species_list
    )

    columns = (
        app.SPECIES_EDIT_columns
    )

    visible_rows = (
        app.SPECIES_EDIT_visible_rows
    )

    start_index = (
        app.SPECIES_EDIT_scroll_row
        * columns
    )

    visible_count = (
        columns
        * visible_rows
    )

    end_index = min(
        len(
            species_list
        ),
        start_index
        + visible_count
    )

    for species_index in range(
        start_index,
        end_index
    ):

        species = (
            species_list[
                species_index
            ]
        )

        preview_pokemon = (
            Pokemon(
                species=species,
                level=100,
                evs=[
                    0,
                    0,
                    0,
                    0,
                    0,
                    0
                ],
                ivs=[
                    31,
                    31,
                    31,
                    31,
                    31,
                    31
                ],
                is_shiny=False,
                front_sprite_number=0,
                back_sprite_number=0
            )
        )

        app.SPECIES_EDIT_preview_pokemon.append(
            preview_pokemon
        )

def consume_species_edit_request():

    request = (
        app.SPECIES_EDIT_pending_request
    )

    if request is None:
        return False

    app.SPECIES_EDIT_pokemon = (
        request["pokemon"]
    )

    app.SPECIES_EDIT_return_state = (
        request["return_state"]
    )

    app.SPECIES_EDIT_pending_request = None

    return True

def open_species_edit(
    pokemon,
    return_state=PKMN_INFO
):

    if pokemon is None:
        return

    app.SPECIES_EDIT_pending_request = {
        "pokemon": pokemon,
        "return_state": return_state
    }

    change_state(
        SPECIES_EDIT
    )

def initialize_species_edit():

    entered_with_request = (
        consume_species_edit_request()
    )

    if not entered_with_request:
        return

    load_species()

    app.SPECIES_EDIT_species_list = sorted(
        SPECIES.values(),
        key=lambda species: species.no
    )

    app.SPECIES_EDIT_sort_mode = (
        "DEXNO"
    )

    app.SPECIES_EDIT_type_filter = None
    app.SPECIES_EDIT_stat_sort = None

    app.SPECIES_EDIT_scroll_row = 0

    app.SPECIES_EDIT_dex_mode = False
    app.SPECIES_EDIT_dex_digit_index = 0

    app.SPECIES_EDIT_error = None

    app.SPECIES_EDIT_hold_direction = None
    app.SPECIES_EDIT_hold_start_time = 0
    app.SPECIES_EDIT_repeat_time = 0

    pokemon = (
        app.SPECIES_EDIT_pokemon
    )

    selected_index = 0

    if pokemon is not None:

        for index, species in enumerate(
            app.SPECIES_EDIT_species_list
        ):

            if (
                species.no
                == pokemon.species_no
            ):

                selected_index = index

                break

    app.SPECIES_EDIT_index = (
        selected_index
    )

    species_number = 1

    if (
        len(
            app.SPECIES_EDIT_species_list
        )
        > 0
    ):

        species_number = (
            app.SPECIES_EDIT_species_list[
                selected_index
            ].no
        )

    species_number = max(
        0,
        min(
            999,
            species_number
        )
    )

    app.SPECIES_EDIT_dex_digits = [
        species_number // 100,
        (
            species_number
            // 10
        ) % 10,
        species_number % 10
    ]

    columns = (
        app.SPECIES_EDIT_columns
    )

    visible_rows = (
        app.SPECIES_EDIT_visible_rows
    )

    selected_row = (
        selected_index
        // columns
    )

    app.SPECIES_EDIT_scroll_row = max(
        0,
        selected_row
        - visible_rows
        + 1
    )

    rebuild_species_edit_preview()

def consume_pkmn_info_request():

    request = (
        app.PKMN_INFO_pending_request
    )

    if request is None:
        return False

    source_pokemon = (
        request["pokemon"]
    )

    app.PKMN_INFO_pokemon = (
        Pokemon.from_pokemon(
            source_pokemon
        )
    )

    app.PKMN_INFO_editable = (
        request["editable"]
    )

    app.PKMN_INFO_species = (
        request["species"]
    )

    app.PKMN_INFO_return_state = (
        request["return_state"]
    )

    app.PKMN_INFO_source = (
        request["source"]
    )

    app.PKMN_INFO_team_index = (
        request["team_index"]
    )

    app.PKMN_INFO_pokemon_index = (
        request["pokemon_index"]
    )

    app.PKMN_INFO_pending_request = None

    return True

def open_pokemon_details(
    pokemon,
    editable,
    return_state,
    source=None,
    team_index=None,
    pokemon_index=None,
    species=False
):

    if pokemon is None:
        return

    app.PKMN_INFO_pending_request = {
        "pokemon": pokemon,
        "editable": editable,
        "species": species,
        "return_state": return_state,
        "source": source,
        "team_index": team_index,
        "pokemon_index": pokemon_index
    }

    change_state(
        PKMN_INFO
    )

def open_team_select(
    mode,
    return_state,
    target=None
):

    valid_modes = (
        "BATTLE",
        "TEAMBUILDER",
        "IMPORT",
        "SAVE"
    )

    if mode not in valid_modes:

        raise ValueError(
            f"Invalid TEAM_SELECT mode: {mode}"
        )

    app.TEAM_SELECT_pending_mode = (
        mode
    )

    app.TEAM_SELECT_pending_return_state = (
        return_state
    )

    app.TEAM_SELECT_pending_target = (
        target
    )

    change_state(
        TEAM_SELECT
    )


def consume_team_select_request(
    old_state
):

    if (
        app.TEAM_SELECT_pending_mode
        is not None
    ):

        app.TEAM_SELECT_mode = (
            app.TEAM_SELECT_pending_mode
        )

        app.TEAM_SELECT_return_state = (
            app.TEAM_SELECT_pending_return_state
        )

        if (
            app.TEAM_SELECT_mode
            in (
                "IMPORT",
                "SAVE"
            )
        ):

            app.TEAM_SELECT_import_target = (
                app.TEAM_SELECT_pending_target
            )

        else:

            app.TEAM_SELECT_import_target = (
                None
            )

        app.TEAM_SELECT_pending_mode = None
        app.TEAM_SELECT_pending_return_state = None
        app.TEAM_SELECT_pending_target = None

        return

    preserving_existing_mode = (
        old_state
        in (
            TEAM_SELECT,
            KEYBOARD,
            PKMN_INFO
        )
    )

    if not preserving_existing_mode:

        app.TEAM_SELECT_mode = (
            "BATTLE"
        )

        app.TEAM_SELECT_import_target = (
            None
        )


def load_team_select_data():

    load_species()

    teams_data = load_teams()

    app.teams_data = (
        teams_data["teams"]
    )

    if (
        app.TEAM_SELECT_mode
        in (
            "IMPORT",
            "SAVE"
        )
    ):

        app.available_teams = [

            team["name"]

            for team
            in app.teams_data

        ]

    elif (
        app.TEAM_SELECT_mode
        == "TEAMBUILDER"
    ):

        app.available_teams = [
            "Create Team"
        ]

        for team in app.teams_data:

            app.available_teams.append(
                team["name"]
            )

    else:

        app.available_teams = [
            "Random Team"
        ]

        for team in app.teams_data:

            app.available_teams.append(
                team["name"]
            )


def restore_team_select_position():

    if (
        app.TEAM_SELECT_restore_index
        is not None
    ):

        desired_index = (
            app.TEAM_SELECT_restore_index
        )

        desired_scroll = (
            app.TEAM_SELECT_restore_scroll
        )

        app.TEAM_SELECT_restore_index = None
        app.TEAM_SELECT_restore_scroll = None

    else:

        desired_index = 0
        desired_scroll = 0

    if len(
        app.available_teams
    ) > 0:

        app.TEAM_SELECT_index = max(
            0,
            min(
                desired_index,
                len(
                    app.available_teams
                ) - 1
            )
        )

    else:

        app.TEAM_SELECT_index = 0

    max_scroll = max(
        0,
        len(
            app.available_teams
        ) - 7
    )

    app.TEAM_SELECT_scroll = max(
        0,
        min(
            desired_scroll,
            max_scroll
        )
    )

    if (
        app.TEAM_SELECT_index
        < app.TEAM_SELECT_scroll
    ):

        app.TEAM_SELECT_scroll = (
            app.TEAM_SELECT_index
        )

    elif (
        app.TEAM_SELECT_index
        >= app.TEAM_SELECT_scroll + 7
    ):

        app.TEAM_SELECT_scroll = max(
            0,
            app.TEAM_SELECT_index - 6
        )


def load_team_select_preview():

    app.selected_team_data = None

    app.TEAM_SELECT_preview_team = []

    if (
        app.TEAM_SELECT_mode
        in (
            "IMPORT",
            "SAVE"
        )
    ):

        team_index = (
            app.TEAM_SELECT_index
        )

    else:

        team_index = (
            app.TEAM_SELECT_index - 1
        )

    if not (
        0
        <= team_index
        < len(
            app.teams_data
        )
    ):

        return

    app.selected_team_data = (
        app.teams_data[
            team_index
        ]
    )

    app.TEAM_SELECT_preview_team = [

        Pokemon.from_dict(
            pokemon_data
        )

        for pokemon_data
        in app.selected_team_data[
            "pokemon"
        ]

    ]


def initialize_team_select(
    old_state
):

    consume_team_select_request(
        old_state
    )

    app.TEAM_SELECT_error = None

    if app.restore_team_select:

        app.restore_team_select = False

        app.player_team = None

        return

    app.player_team = None
    app.TEAM_SELECT_team_sent = False
    app.TEAM_SELECT_opponent_team = None
    app.TEAM_SELECT_submenu = False
    app.TEAM_SELECT_selecting_pokemon = False

    load_team_select_data()

    restore_team_select_position()

    load_team_select_preview()


def initialize_team_preview(
    old_state
):

    if old_state != TEAM_SELECT:
        return

    load_species()

    app.TEAM_PREVIEW_index = 0
    app.TEAM_PREVIEW_column = 0

    if (
        app.connection_socket
        is not None
    ):

        app.opponent_team = (
            app.TEAM_SELECT_opponent_team
        )

    app.player_lead = None
    app.opponent_lead = None

    app.TEAM_PREVIEW_ready_sent = False
    app.TEAM_PREVIEW_opponent_ready = False


def initialize_pkmn_info(
    old_state
):

    entered_with_request = (
        consume_pkmn_info_request()
    )

    returning_from_keyboard = (
        old_state == KEYBOARD
        and
        not entered_with_request
    )

    if returning_from_keyboard:
        return

    if (
        app.PKMN_INFO_pokemon
        is None
    ):
        return

    if app.PKMN_INFO_species:

        app.PKMN_INFO_editable = False

    if app.PKMN_INFO_editable:

        app.PKMN_INFO_index = 0

    else:

        app.PKMN_INFO_index = 3

    app.PKMN_INFO_mode = "MAIN"

    app.PKMN_INFO_ev_index = 0
    app.PKMN_INFO_stats_index = 0
    app.PKMN_INFO_move_index = 0
    app.PKMN_INFO_learnset_index = 0

    app.PKMN_INFO_selecting_move = False
    app.PKMN_INFO_error = None
    app.PKMN_INFO_info_mode = "ACTUAL"

def initialize_keyboard():

    pygame.key.start_text_input()

    app.KEYBOARD_row = 0
    app.KEYBOARD_column = 0

    if (
        app.KEYBOARD_mode
        == "PLAYER_NAME"
    ):

        app.KEYBOARD_text = (
            app.player_name
        )

    elif (
        app.KEYBOARD_mode
        == "RENAME_TEAM"
        and
        app.KEYBOARD_team_index
        is not None
    ):

        save_data = (
            load_save()
        )

        team_index = (
            app.KEYBOARD_team_index
        )

        if (
            0
            <= team_index
            < len(
                save_data["teams"]
            )
        ):

            app.KEYBOARD_text = (
                save_data["teams"][
                    team_index
                ]["name"]
            )

        else:

            app.KEYBOARD_text = ""

    elif (
        app.KEYBOARD_mode
        == "POKEMON_NICKNAME"
        and
        app.KEYBOARD_pokemon
        is not None
    ):

        app.KEYBOARD_text = (
            app.KEYBOARD_pokemon.nickname
        )

    elif (
        app.KEYBOARD_mode
        == "ONLINE_ROOM_CODE"
    ):

        app.KEYBOARD_text = (
            app.ONLINE_join_code
        )

    else:

        app.KEYBOARD_text = ""


def initialize_options():

    app.OPTIONS_scroll = 0
    app.OPTIONS_index = 0


def initialize_options_music():

    app.OPTIONS_MUSIC_index = 0
    app.OPTIONS_MUSIC_scroll = 0

    app.OPTIONS_MUSIC_hold_direction = None
    app.OPTIONS_MUSIC_hold_start_time = 0
    app.OPTIONS_MUSIC_repeat_time = 0

    app.music_data = (
        load_music_data()
    )


def initialize_battle_intro_players_exit():
    
    app.BATTLE_INTRO_start_time = (
        pygame.time.get_ticks()
    )

    app.BATTLE_INTRO_player_x = (
        X_BATTLE_INTRO_PLAYER_START
    )

    app.BATTLE_INTRO_opponent_x = (
        X_BATTLE_INTRO_OPPONENT_START
    )

    app.BATTLE_INTRO_player_ball_x = (
        X_BATTLE_INTRO_PLAYER_START
        + 45
    )

    app.BATTLE_INTRO_player_ball_y = (
        Y_BATTLE_INTRO_PLAYER_START
        + 17
    )

    app.BATTLE_INTRO_player_ball_released = False

    app.BATTLE_INTRO_player_frame = 0

    app.BATTLE_advance_requested = False

    app.BATTLE_INTRO_player_ball_release_x = (
        app.BATTLE_INTRO_player_ball_x
    )

    app.BATTLE_INTRO_player_ball_release_y = (
        app.BATTLE_INTRO_player_ball_y
    )

    app.BATTLE_INTRO_player_ball_throw_start_time = 0
    app.BATTLE_INTRO_player_ball_rotation = 0

def initialize_battle_intro_pokeball_throw():

    pass

def initialize_single_menu():

    app.SINGLE_MENU_index = 0

    trainers_data = load_trainers()

    app.trainers_data = (
        trainers_data["trainers"]
    )


def initialize_single_menu_trainer():

    if app.restore_single_menu_trainer:

        app.restore_single_menu_trainer = False

        return

    app.SINGLE_MENU_TRAINER_index = 0

    app.single_battle_mode = None
    app.selected_trainer_data = None

    trainers_data = load_trainers()

    app.trainers_data = (
        trainers_data["trainers"]
    )

    teams_data = load_teams()

    app.teams_data = (
        teams_data["teams"]
    )

    app.teams_data = [

        team

        for team
        in app.teams_data

        if team["name"]
        != "Random Team"

    ]

    app.SINGLE_MENU_TRAINER_selected_trainer = 0

    trainer = (
        app.trainers_data[
            app.SINGLE_MENU_TRAINER_selected_trainer
        ]
    )

    app.SINGLE_MENU_TRAINER_preview_team = [

        Pokemon.from_dict(
            pokemon_data
        )

        for pokemon_data
        in trainer["team"]

    ]

    if len(
        app.teams_data
    ) == 0:

        app.SINGLE_MENU_TRAINER_selected_team = None

    else:

        app.SINGLE_MENU_TRAINER_selected_team = 0

    app.SINGLE_MENU_TRAINER_my_team_preview = []

    if (
        app.SINGLE_MENU_TRAINER_selected_team
        is None
    ):

        return

    selected_team = (
        app.teams_data[
            app.SINGLE_MENU_TRAINER_selected_team
        ]
    )

    app.SINGLE_MENU_TRAINER_my_team_preview = [

        Pokemon.from_dict(
            pokemon_data
        )

        for pokemon_data
        in selected_team[
            "pokemon"
        ]

    ]


def initialize_lan_host_join():

    app.LAN_HOST_JOIN_index = 0


def initialize_lan_host(
    old_state
):

    if old_state != LAN_HOST_JOIN:
        return

    app.LAN_HOST_last_broadcast_time = 0

    app.LAN_HOST_ip_address = (
        get_local_ip()
    )

    app.LAN_HOST_server_socket = (
        create_server(
            app.LAN_HOST_ip_address
        )
    )

    app.LAN_HOST_client_socket = None
    app.LAN_HOST_connected = False


def initialize_lan_join(
    old_state
):

    if old_state != LAN_HOST_JOIN:
        return

    app.LAN_JOIN_discovery_socket = (
        listen_for_hosts()
    )

    app.LAN_JOIN_connected = False
    app.LAN_JOIN_discovered_host_ip = None
    app.LAN_JOIN_client_socket = None

def change_state(
    new_state
):

    old_state = (
        app.state
    )

    app.previous_state = (
        old_state
    )

    if new_state == LAN_HOST_JOIN:

        initialize_lan_host_join()

    elif new_state == LAN_HOST:

        initialize_lan_host(
            old_state
        )

    elif new_state == LAN_JOIN:

        initialize_lan_join(
            old_state
        )

    elif new_state == ONLINE_MENU:

        initialize_online_menu()

    elif new_state == ONLINE_HOST:

        initialize_online_host(
            old_state
        )

    elif new_state == ONLINE_JOIN:

        initialize_online_join(
            old_state
        )

    elif new_state == TEAM_SELECT:

        initialize_team_select(
            old_state
        )

    elif new_state == TEAM_PREVIEW:

        initialize_team_preview(
            old_state
        )

    elif new_state == BATTLE_START:

        initialize_battle_start(
            old_state
        )

    elif new_state == PKMN_INFO:

        initialize_pkmn_info(
            old_state
        )

    elif new_state == SPECIES_EDIT:

        initialize_species_edit()

    elif new_state == OPTIONS:

        initialize_options()

    elif new_state == KEYBOARD:

        initialize_keyboard()

    elif new_state == OPTIONS_MUSIC:

        initialize_options_music()

    elif new_state == SINGLE_MENU:

        initialize_single_menu()

    elif new_state == SINGLE_MENU_TRAINER:

        initialize_single_menu_trainer()

    elif new_state == BATTLE_INTRO_PLAYERS_EXIT:

        initialize_battle_intro_players_exit()

    elif (
        new_state
        == BATTLE_INTRO_POKEBALL_THROW
    ):

        initialize_battle_intro_pokeball_throw()


    update_music_for_state_change(
        old_state,
        new_state
    )

    app.state = (
        new_state
    )