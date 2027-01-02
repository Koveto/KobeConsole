from constants import *
from func import *
from pkmn import *
from save import *
from controls_menu import initialize_controls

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
    BATTLE_RESOLVE_TURN,
    BATTLE_PRESENT_NEXT_EVENT,
    BATTLE_SWITCH,
    BATTLE_MOVE_TEXT,
    BATTLE_MOVE_ANIMATION,
    BATTLE_DAMAGE,
    BATTLE_FAINT,
    BATTLE_FORCE_SWITCH,
    BATTLE_AI_FORCE_SWITCH,
    BATTLE_WAITING_FOR_OPPONENT,
    BATTLE_RESULT_TEXT,
    BATTLE_OUTCOME_TEXT,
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

def initialize_battle_result_text():

    event = (
        get_current_battle_turn_event()
    )

    app.BATTLE_current_event = event

    if not isinstance(
        event,
        dict
    ):

        start_battle_text(
            ""
        )

        return

    event_type = str(
        event.get(
            "type",
            ""
        )
    ).upper()

    if event_type == "HEAL_FAILED":
        start_battle_text("BUT IT FAILED!")
        return

    if event_type == "HEAL_TEXT":
        pokemon_name = str(event.get("pokemon_name", "POKEMON")).upper()
        start_battle_text(f"{pokemon_name}\nRESTORED HP!")
        return

    if event_type in ("CONFUSION_TEXT", "CONFUSION_HURT", "CONFUSION_END", "CONFUSION_APPLIED", "CONFUSION_FAILED"):
        pokemon_name = str(event.get("pokemon_name", "POKEMON")).upper()
        if event_type == "CONFUSION_TEXT":
            start_battle_text(f"{pokemon_name} IS\nCONFUSED!")
        elif event_type == "CONFUSION_HURT":
            start_battle_text("IT HURT ITSELF\nIN CONFUSION!")
        elif event_type == "CONFUSION_END":
            start_battle_text(f"{pokemon_name} SNAPPED\nOUT OF CONFUSION!")
        elif event_type == "CONFUSION_APPLIED":
            start_battle_text(f"{pokemon_name} BECAME\nCONFUSED!")
        else:
            start_battle_text("BUT IT FAILED!")
        return

    if event_type == "ACTION_SKIPPED":

        reason = str(
            event.get(
                "reason",
                ""
            )
        ).upper()

        pokemon_name = str(
            event.get(
                "pokemon_name",
                "POKEMON"
            )
        ).upper()

        if reason == "PARALYSIS":

            start_battle_text(
                (
                    f"{pokemon_name} IS PARALYZED\n"
                    "AND UNABLE TO MOVE!"
                )
            )

            return

        if reason == "SLEEP":

            start_battle_text(
                (
                    f"{pokemon_name} IS\n"
                    "FAST ASLEEP!"
                )
            )

            return

        if reason == "FREEZE":
            start_battle_text(
                (
                    f"{pokemon_name} IS\n"
                    "FROZEN SOLID!"
                )
            )
            return
        if reason == "FAKE_OUT_FAILED":
            start_battle_text("BUT IT FAILED!")
            return
        if reason == "FLINCH":
            start_battle_text(
                (
                    f"{pokemon_name} FLINCHED\n"
                    "AND COULDN'T MOVE!"
                )
            )
            return
        start_battle_text(
            ""
        )

        return

    if event_type == "WAKE_UP":

        pokemon_name = str(
            event.get(
                "pokemon_name",
                "POKEMON"
            )
        ).upper()

        start_battle_text(
            (
                f"{pokemon_name}\n"
                "WOKE UP!"
            )
        )

        return

    if event_type == "THAW_OUT":

        pokemon_name = str(
            event.get(
                "pokemon_name",
                "POKEMON"
            )
        ).upper()

        start_battle_text(
            (
                f"{pokemon_name}\n"
                "THAWED OUT!"
            )
        )

        return

    if event_type == "POISON_TEXT":

        pokemon_name = str(
            event.get(
                "pokemon_name",
                "POKEMON"
            )
        ).upper()

        status = (
            Pokemon.normalize_status(
                event.get(
                    "status"
                )
            )
        )

        if status == "BURN":

            start_battle_text(
                (
                    f"{pokemon_name} IS HURT\n"
                    "BY ITS BURN!"
                )
            )

            return

        start_battle_text(
            (
                f"{pokemon_name} IS HURT\n"
                "BY POISON!"
            )
        )

        return

    if event_type == "MISS":

        start_battle_text(
            "BUT IT MISSED!"
        )

        return

    if event_type == "CRITICAL_HIT":

        start_battle_text(
            "A CRITICAL HIT!"
        )

        return

    if event_type == "EFFECTIVENESS":

        try:

            effectiveness = float(
                event.get(
                    "effectiveness",
                    1.0
                )
            )

        except (
            TypeError,
            ValueError
        ):

            effectiveness = 1.0

        if effectiveness == 0.0:

            start_battle_text(
                "IT HAD NO EFFECT."
            )

            return

        if effectiveness > 1.0:

            start_battle_text(
                "IT IS SUPER EFFECTIVE!"
            )

            return

        if effectiveness < 1.0:

            start_battle_text(
                "IT IS NOT VERY EFFECTIVE..."
            )

            return

        start_battle_text(
            ""
        )

        return

    if event_type == "STATUS_CHANGE":

        side = (
            event.get(
                "side"
            )
        )

        team = (
            get_battle_side_team(
                side
            )
        )

        try:

            pokemon_index = int(
                event.get(
                    "pokemon_index"
                )
            )

        except (
            TypeError,
            ValueError
        ):

            pokemon_index = -1

        if (
            0
            <= pokemon_index
            < len(
                team
            )
        ):

            pokemon_name = (
                team[
                    pokemon_index
                ].nickname
            )

        else:

            pokemon_name = "POKEMON"

        pokemon_name = str(
            pokemon_name
        ).upper()

        applied = bool(
            event.get(
                "applied",
                False
            )
        )

        requested_status = (
            Pokemon.normalize_status(
                event.get(
                    "requested_status"
                )
            )
        )

        reason = str(
            event.get(
                "reason",
                ""
            )
        ).upper()

        if applied:

            status_messages = {
                "PARALYSIS": "WAS PARALYZED!",
                "BURN": "WAS BURNED!",
                "POISON": "WAS POISONED!",
                "BAD_POISON": "WAS BADLY POISONED!",
                "SLEEP": "FELL ASLEEP!",
                "FREEZE": "WAS FROZEN SOLID!"
            }

            status_message = (
                status_messages.get(
                    requested_status
                )
            )

            if status_message is not None:

                start_battle_text(
                    (
                        f"{pokemon_name}\n"
                        f"{status_message}"
                    )
                )

                return

            start_battle_text(
                (
                    f"{pokemon_name}\n"
                    "WAS AFFLICTED!"
                )
            )

            return

        if reason == "ALREADY_STATUS":

            start_battle_text(
                (
                    f"{pokemon_name} IS INFLICTED\n"
                    "WITH AN AILMENT!"
                )
            )

            return

        if reason == "IMMUNE":

            start_battle_text(
                (
                    "IT DOESN'T AFFECT\n"
                    f"{pokemon_name}!"
                )
            )

            return

        start_battle_text(
            "BUT IT FAILED!"
        )

        return

    start_battle_text(
        ""
    )

def initialize_battle_faint():

    event = (
        get_current_battle_turn_event()
    )

    app.BATTLE_current_event = (
        event
    )

    app.BATTLE_event_start_time = (
        pygame.time.get_ticks()
    )

    app.BATTLE_faint_text_hold_start_time = 0

    app.BATTLE_force_switch_side = None
    app.BATTLE_force_switch_fainted_index = None

    if not isinstance(
        event,
        dict
    ):

        start_battle_text(
            ""
        )

        return

    pokemon_name = str(
        event.get(
            "pokemon_name",
            "POKEMON"
        )
    ).upper()

    start_battle_text(
        (
            f"{pokemon_name}\n"
            "FAINTED!"
        )
    )

def initialize_battle_damage():

    event = (
        get_current_battle_turn_event()
    )

    app.BATTLE_current_event = (
        event
    )

    app.BATTLE_event_start_time = (
        pygame.time.get_ticks()
    )

    app.BATTLE_damage_target_side = None
    app.BATTLE_damage_hp_before = 0
    app.BATTLE_damage_hp_after = 0

    app.BATTLE_damage_blink_visible = True
    app.BATTLE_damage_drain_start_time = 0
    app.BATTLE_damage_end_hold_start_time = 0

    if not isinstance(
        event,
        dict
    ):

        return

    target_side = (
        event.get(
            "side"
        )
    )

    try:

        pokemon_index = int(
            event.get(
                "pokemon_index"
            )
        )

        hp_before = int(
            event.get(
                "hp_before"
            )
        )

        hp_after = int(
            event.get(
                "hp_after"
            )
        )

    except (
        TypeError,
        ValueError
    ):

        return

    team = (
        get_battle_side_team(
            target_side
        )
    )

    if not (
        0
        <= pokemon_index
        < len(
            team
        )
    ):

        return

    pokemon = (
        team[
            pokemon_index
        ]
    )

    hp_before = max(
        0,
        min(
            pokemon.hp_max,
            hp_before
        )
    )

    hp_after = max(
        0,
        min(
            pokemon.hp_max if event.get("type") == "HEAL" else hp_before,
            hp_after
        )
    )

    app.BATTLE_damage_target_side = (
        target_side
    )

    app.BATTLE_damage_hp_before = (
        hp_before
    )

    app.BATTLE_damage_hp_after = (
        hp_after
    )

    if (
        target_side
        == TEXT_BATTLE_SIDE_0
    ):

        app.BATTLE_displayed_player_hp = (
            hp_before
        )

    elif (
        target_side
        == TEXT_BATTLE_SIDE_1
    ):

        app.BATTLE_displayed_opponent_hp = (
            hp_before
        )

    pokemon.hp_current = (
        hp_after
    )

    if (
        event.get(
            "status"
        )
        == "BAD_POISON"
        and
        event.get(
            "bad_poison_counter_after"
        )
        is not None
    ):

        try:

            counter_after = int(
                event.get(
                    "bad_poison_counter_after"
                )
            )

        except (
            TypeError,
            ValueError
        ):

            counter_after = 0

        pokemon.bad_poison_counter = max(
            0,
            min(
                15,
                counter_after
            )
        )

def get_current_battle_turn_event():

    events = (
        app.BATTLE_turn_events
        or []
    )

    event_index = (
        app.BATTLE_turn_event_index
    )

    if not (
        0
        <= event_index
        < len(
            events
        )
    ):

        return None

    event = (
        events[
            event_index
        ]
    )

    if not isinstance(
        event,
        dict
    ):

        return None

    return event

def advance_battle_turn_event():

    app.BATTLE_turn_event_index += 1

    app.BATTLE_current_event = None

    change_state(
        BATTLE_PRESENT_NEXT_EVENT
    )

def initialize_battle_move_text():

    event = (
        get_current_battle_turn_event()
    )

    app.BATTLE_current_event = (
        event
    )

    app.BATTLE_event_start_time = (
        pygame.time.get_ticks()
    )

    app.BATTLE_move_text_hold_start_time = 0

    if event is None:

        start_battle_text(
            ""
        )

        return

    pokemon_name = str(
        event.get(
            "pokemon_name",
            "POKEMON"
        )
    ).upper()

    move_name = str(
        event.get(
            "move_name",
            "MOVE"
        )
    ).upper()

    start_battle_text(
        (
            f"{pokemon_name}\n"
            f"USED {move_name}!"
        )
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

    player_pokemon = (
        player_team[
            player_lead
        ]
    )

    opponent_pokemon = (
        opponent_team[
            opponent_lead
        ]
    )

    app.DAMAGE_CALCULATOR_attacker = (
        Pokemon.from_pokemon(
            player_pokemon
        )
    )

    if app.option_omniscient:

        app.DAMAGE_CALCULATOR_defender = (
            Pokemon.from_pokemon(
                opponent_pokemon
            )
        )

    else:

        app.DAMAGE_CALCULATOR_defender = (
            Pokemon.from_species_number(
                opponent_pokemon.species_no,
                level=(
                    opponent_pokemon.level
                ),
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
                moves=[],
                is_shiny=False,
                front_sprite_number=0,
                back_sprite_number=0,
                status=None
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

    #
    # Core battle initialization.
    #

    app.BATTLE_initialized = False
    app.BATTLE_init_sent = False

    app.BATTLE_background_index = None

    # Volatile confusion is battle-only, never saved to Pokemon.
    app.BATTLE_confusion_turns = {
        TEXT_BATTLE_SIDE_0: {},
        TEXT_BATTLE_SIDE_1: {}
    }

    app.BATTLE_advance_requested = False

    #
    # Ordinary battles begin with fully healed teams.
    #
    # Endless Battle preserves the player's HP and
    # persistent status after the first victory.
    #

    continuing_endless = (
        app.game_mode == "ENDLESS"
        and app.endless_active
        and app.endless_wins > 0
        and not is_multiplayer_battle()
    )

    if continuing_endless:

        #
        # Preserve HP, fainting, and persistent status.
        # Remove temporary battle stat modifiers.
        #

        for pokemon in app.player_team or []:

            if pokemon is None:
                continue

            pokemon.reset_stat_modifiers()

            pokemon.bad_poison_counter = 0

    else:

        #
        # New Endless runs and ordinary battles
        # begin fully healed.
        #

        heal_battle_team(
            app.player_team
        )

    #
    # Every opponent begins fully healed.
    #

    heal_battle_team(
        app.opponent_team
    )

    #
    # Battle text.
    #

    app.BATTLE_text = ""
    app.BATTLE_text_visible_characters = 0
    app.BATTLE_text_last_time = 0
    app.BATTLE_text_complete = False

    app.BATTLE_move_text_hold_start_time = 0
    app.BATTLE_faint_text_hold_start_time = 0

    #
    # Pending actions and resolved-turn data.
    #

    app.BATTLE_fake_out_eligible = {
        TEXT_BATTLE_SIDE_0: True,
        TEXT_BATTLE_SIDE_1: True
    }
    app.BATTLE_player_pending_action = None
    app.BATTLE_opponent_pending_action = None
    app.BATTLE_ai_last_action_was_voluntary_switch = False

    app.BATTLE_turn_resolution = None
    app.BATTLE_turn_actions = []

    app.BATTLE_turn_events = []
    app.BATTLE_turn_event_index = 0
    app.BATTLE_resolution_ready = False

    app.BATTLE_current_event = None
    app.BATTLE_event_start_time = 0

    #
    # Move presentation.
    #

    app.BATTLE_animation_phase = None

    app.BATTLE_player_offset_x = 0
    app.BATTLE_player_offset_y = 0

    app.BATTLE_opponent_offset_x = 0
    app.BATTLE_opponent_offset_y = 0

    app.BATTLE_flash_alpha = 0
    app.BATTLE_flash_color = (
        255,
        255,
        255
    )

    #
    # Damage presentation.
    #

    app.BATTLE_damage_target_side = None
    app.BATTLE_damage_hp_before = 0
    app.BATTLE_damage_hp_after = 0

    app.BATTLE_damage_blink_visible = True
    app.BATTLE_damage_drain_start_time = 0
    app.BATTLE_damage_end_hold_start_time = 0

    #
    # Normal switch presentation.
    #

    app.BATTLE_switch_side = None
    app.BATTLE_switch_from_index = None
    app.BATTLE_switch_to_index = None

    app.BATTLE_switch_phase = None
    app.BATTLE_switch_phase_start_time = 0

    app.BATTLE_switch_opponent_ball_visible = False

    app.BATTLE_switch_opponent_ball_row = (
        NUM_POKEBALL_CLOSED_ROW
    )

    app.BATTLE_switch_opponent_ball_y = (
        Y_BATTLE_SWITCH_OPPONENT_RECALL_BALL
    )

    app.BATTLE_switch_opponent_pokemon_alpha = 255
    app.BATTLE_switch_opponent_pokemon_scale = 1.0

    #
    # Forced replacement.
    #

    app.BATTLE_force_switch_side = None
    app.BATTLE_force_switch_fainted_index = None

    app.BATTLE_FORCE_SWITCH_index = 0
    app.BATTLE_FORCE_SWITCH_error = None

    #
    # Waiting and outcome state.
    #

    app.BATTLE_waiting_reason = None
    app.BATTLE_outcome = None

    #
    # Battle intro presentation.
    #

    app.BATTLE_INTRO_start_time = 0

    app.BATTLE_INTRO_player_x = (
        X_BATTLE_INTRO_PLAYER_START
    )

    app.BATTLE_INTRO_opponent_x = (
        X_BATTLE_INTRO_OPPONENT_START
    )

    app.BATTLE_INTRO_player_frame = 0

    app.BATTLE_INTRO_player_ball_x = 0
    app.BATTLE_INTRO_player_ball_y = 0

    app.BATTLE_INTRO_player_ball_released = False

    app.BATTLE_INTRO_player_ball_release_x = 0
    app.BATTLE_INTRO_player_ball_release_y = 0

    app.BATTLE_INTRO_player_ball_start_x = 0
    app.BATTLE_INTRO_player_ball_start_y = 0

    app.BATTLE_INTRO_player_ball_throw_start_time = 0
    app.BATTLE_INTRO_player_ball_rotation = 0

    app.BATTLE_INTRO_player_pokemon_y = (
        Y_BATTLE_INTRO_PLAYER_POKEMON_START
    )

    app.BATTLE_INTRO_pokemon_appear_start_time = 0

    app.BATTLE_INTRO_opponent_ball_row = (
        NUM_POKEBALL_CLOSED_ROW
    )

    app.BATTLE_INTRO_opponent_pokemon_alpha = 0
    app.BATTLE_INTRO_opponent_ball_visible = True

    #
    # Battle-command selections.
    #

    app.BATTLE_COMMAND_row = 0
    app.BATTLE_COMMAND_column = 0

    app.BATTLE_MOVE_SELECT_index = 0
    app.BATTLE_MOVE_SELECT_show_info = False

    app.BATTLE_POKEMON_SELECT_index = 0
    app.BATTLE_POKEMON_SELECT_error = None

    app.BATTLE_INFO_SELECT_row = 0
    app.BATTLE_INFO_SELECT_column = 0

    #
    # Battle calculator.
    #

    app.DAMAGE_CALCULATOR_battle_mode = False
    app.DAMAGE_CALCULATOR_return_state = None

    app.BATTLE_CALCULATOR_SELECT_row = 0
    app.BATTLE_CALCULATOR_SELECT_column = 0
    app.BATTLE_CALCULATOR_SELECT_target = None

    #
    # Initialize displayed HP after healing.
    #

    app.BATTLE_displayed_player_hp = 0
    app.BATTLE_displayed_opponent_hp = 0

    player_pokemon = (
        get_active_player_pokemon()
    )

    opponent_pokemon = (
        get_active_opponent_pokemon()
    )

    if player_pokemon is not None:

        app.BATTLE_displayed_player_hp = (
            player_pokemon.hp_current
        )

    if opponent_pokemon is not None:

        app.BATTLE_displayed_opponent_hp = (
            opponent_pokemon.hp_current
        )

    #
    # Initialize trainer presentation.
    #

    opponent_name, opponent_sprite = (
        get_battle_opponent_profile()
    )

    app.opponent_name = (
        opponent_name
    )

    app.opponent_sprite = (
        opponent_sprite
    )

    #
    # Single-player is its own authority.
    #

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
                "CHALLENGES YOU!"
            )
        )

def initialize_battle_revealed_information():

    reset_battle_revealed_information()

    opponent_lead = (
        app.opponent_lead
    )

    if opponent_lead is None:

        opponent_lead = 0

    reveal_battle_opponent_pokemon(
        opponent_lead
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

    already_initialized = (
        len(
            app.SPECIES_EDIT_species_list
        )
        > 0
    )

    #
    # Only create the default ordering on the first visit.
    #
    # Later visits preserve:
    #
    # - species list order
    # - sort mode
    # - stat sort
    # - type filter
    # - cursor index
    # - scroll row
    #

    if not already_initialized:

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

    #
    # These are temporary interaction states. They should reset
    # whenever Species Edit is opened.
    #

    app.SPECIES_EDIT_dex_mode = False
    app.SPECIES_EDIT_dex_digit_index = 0

    app.SPECIES_EDIT_error = None

    app.SPECIES_EDIT_hold_direction = None
    app.SPECIES_EDIT_hold_start_time = 0
    app.SPECIES_EDIT_repeat_time = 0

    species_list = (
        app.SPECIES_EDIT_species_list
    )

    pokemon = (
        app.SPECIES_EDIT_pokemon
    )

    #
    # If the preserved list is empty because a filter produced no
    # results, there is no valid selection to synchronize.
    #

    if len(
        species_list
    ) == 0:

        app.SPECIES_EDIT_index = 0
        app.SPECIES_EDIT_scroll_row = 0

        app.SPECIES_EDIT_dex_digits = [
            0,
            0,
            1
        ]

        rebuild_species_edit_preview()

        return

    #
    # On the first visit, synchronize the cursor to the Pokémon's
    # current species.
    #
    # On later visits, preserve the existing cursor and scroll
    # position. This keeps the user's place in the sorted or
    # filtered list.
    #

    if not already_initialized:

        selected_index = 0

        if pokemon is not None:

            for index, species in enumerate(
                species_list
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

    else:

        app.SPECIES_EDIT_index = max(
            0,
            min(
                app.SPECIES_EDIT_index,
                len(
                    species_list
                ) - 1
            )
        )

        columns = (
            app.SPECIES_EDIT_columns
        )

        visible_rows = (
            app.SPECIES_EDIT_visible_rows
        )

        total_rows = (
            (
                len(
                    species_list
                )
                + columns
                - 1
            )
            // columns
        )

        maximum_scroll_row = max(
            0,
            total_rows
            - visible_rows
        )

        app.SPECIES_EDIT_scroll_row = max(
            0,
            min(
                app.SPECIES_EDIT_scroll_row,
                maximum_scroll_row
            )
        )

    #
    # Keep the DEX-number entry initialized to the currently
    # selected species without entering DEX mode.
    #

    selected_species = (
        species_list[
            app.SPECIES_EDIT_index
        ]
    )

    species_number = max(
        0,
        min(
            999,
            selected_species.no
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
    initialize_controls(app)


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

    app.SINGLE_MENU_reset_hold_start_time = 0
    app.SINGLE_MENU_reset_confirmation = False
    app.SINGLE_MENU_reset_complete = False

    trainers_data = (
        load_trainers()
    )

    app.trainers_data = (
        trainers_data[
            "trainers"
        ]
    )


def initialize_single_menu_trainer():

    if app.restore_single_menu_trainer:

        app.restore_single_menu_trainer = False

        return

    app.SINGLE_MENU_TRAINER_index = 0
    app.SINGLE_MENU_TRAINER_hold_direction = 0
    app.SINGLE_MENU_TRAINER_hold_start_time = 0
    app.SINGLE_MENU_TRAINER_repeat_time = 0
    app.SINGLE_MENU_TRAINER_browsing = False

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

def initialize_battle_switch():

    event = (
        get_current_battle_turn_event()
    )

    app.BATTLE_current_event = (
        event
    )

    app.BATTLE_switch_side = None
    app.BATTLE_switch_from_index = None
    app.BATTLE_switch_to_index = None

    app.BATTLE_switch_phase = None

    app.BATTLE_switch_phase_start_time = (
        pygame.time.get_ticks()
    )

    app.BATTLE_player_offset_x = 0
    app.BATTLE_player_offset_y = 0

    app.BATTLE_opponent_offset_x = 0
    app.BATTLE_opponent_offset_y = 0

    app.BATTLE_switch_opponent_ball_visible = False

    app.BATTLE_switch_opponent_ball_row = (
        NUM_POKEBALL_CLOSED_ROW
    )

    app.BATTLE_switch_opponent_ball_y = (
        Y_BATTLE_SWITCH_OPPONENT_RECALL_BALL
    )

    app.BATTLE_switch_opponent_pokemon_alpha = 255
    app.BATTLE_switch_opponent_pokemon_scale = 1.0

    if not isinstance(
        event,
        dict
    ):

        start_battle_text(
            ""
        )

        return

    side = (
        event.get(
            "side"
        )
    )

    forced_switch = bool(
        event.get(
            "forced",
            False
        )
    )

    try:

        from_index = int(
            event.get(
                "from_index"
            )
        )

        to_index = int(
            event.get(
                "to_index"
            )
        )

    except (
        TypeError,
        ValueError
    ):

        start_battle_text(
            ""
        )

        return

    team = (
        get_battle_side_team(
            side
        )
    )

    if not (
        0
        <= from_index
        < len(
            team
        )
        and
        0
        <= to_index
        < len(
            team
        )
    ):

        start_battle_text(
            ""
        )

        return

    outgoing_pokemon = (
        team[
            from_index
        ]
    )

    incoming_pokemon = (
        team[
            to_index
        ]
    )

    #
    # Bad poison remains on the outgoing Pokemon, but its escalating
    # damage counter resets whenever it leaves battle.
    #

    outgoing_pokemon.bad_poison_counter = 0


    #
    # Clear temporary battle stat modifiers when switching out.
    #
    # This includes Focus Energy's critical-hit bonus.
    #

    outgoing_pokemon.reset_stat_modifiers()

    app.BATTLE_switch_side = (
        side
    )

    app.BATTLE_switch_from_index = (
        from_index
    )

    app.BATTLE_switch_to_index = (
        to_index
    )

    outgoing_name = str(
        outgoing_pokemon.nickname
    ).upper()

    incoming_name = str(
        incoming_pokemon.nickname
    ).upper()

    if (
        side
        == TEXT_BATTLE_SIDE_0
    ):

        app.BATTLE_switch_phase = (
            "PLAYER_OUT"
        )

        if forced_switch:

            start_battle_text(
                (
                    f"GO! {incoming_name}!"
                )
            )

        else:

            start_battle_text(
                (
                    f"COME BACK {outgoing_name}!\n"
                    f"GO! {incoming_name}!"
                )
            )

        return

    if (
        side
        == TEXT_BATTLE_SIDE_1
    ):

        app.BATTLE_switch_phase = (
            "OPPONENT_RECALL_OPEN"
        )

        app.BATTLE_switch_opponent_ball_visible = (
            True
        )

        if forced_switch:

            start_battle_text(
                (
                    f"GO! {incoming_name}!"
                )
            )

        else:

            trainer_name = str(
                app.opponent_name
                or
                "TRAINER"
            ).upper()

            start_battle_text(
                (
                    f"{trainer_name} WITHDRAWS "
                    f"{outgoing_name}!\n"
                    f"GO! {incoming_name}!"
                )
            )

        return

    start_battle_text(
        ""
    )

def initialize_battle_outcome_text():

    resolution = (
        app.BATTLE_turn_resolution
    )

    if not isinstance(
        resolution,
        dict
    ):

        app.BATTLE_outcome = None

        start_battle_text(
            "BATTLE OVER!"
        )

        return

    battle_result = (
        resolution.get(
            "battle_result"
        )
    )

    app.BATTLE_outcome = (
        battle_result
    )

    if (
        battle_result
        == TEXT_BATTLE_SIDE_0
    ):

        start_battle_text(
            "YOU WON!"
        )

        return

    if (
        battle_result
        == TEXT_BATTLE_SIDE_1
    ):

        start_battle_text(
            (
                "YOU HAVE NO MORE\n"
                "POKEMON THAT CAN FIGHT!"
            )
        )

        return

    if battle_result == "DRAW":

        start_battle_text(
            (
                "THE BATTLE ENDED\n"
                "IN A DRAW!"
            )
        )

        return

    start_battle_text(
        "BATTLE OVER!"
    )

def initialize_battle_info_select():

    #
    # BATTLE DETAILS is the default selection every time the
    # player freshly enters the battle INFO menu.
    #

    if (
        app.previous_state
        != BATTLE_DETAILS
        and
        app.previous_state
        != PKMN_INFO
    ):

        app.BATTLE_INFO_SELECT_section = (
            "DETAILS"
        )

    app.BATTLE_INFO_SELECT_row = max(
        0,
        min(
            1,
            app.BATTLE_INFO_SELECT_row
        )
    )

    app.BATTLE_INFO_SELECT_column = max(
        0,
        min(
            5,
            app.BATTLE_INFO_SELECT_column
        )
    )

def get_battle_stage_percentage(
    stat_name,
    stage
):

    stat_name = str(
        stat_name
    ).upper()

    stage = (
        Pokemon.normalize_modifier(
            stage
        )
    )

    #
    # Accuracy and Evasion use thirds.
    #
    # Positive:
    #   (3 + stage) / 3
    #
    # Negative:
    #   3 / (3 + abs(stage))
    #

    if stat_name in (
        "ACC",
        "EVA"
    ):

        if stage >= 0:

            multiplier = (
                (
                    3
                    + stage
                )
                / 3
            )

        else:

            multiplier = (
                3
                / (
                    3
                    + abs(
                        stage
                    )
                )
            )

    #
    # Attack, Defense, Special Attack, Special Defense, and Speed
    # use halves.
    #
    # Positive:
    #   (2 + stage) / 2
    #
    # Negative:
    #   2 / (2 + abs(stage))
    #

    else:

        if stage >= 0:

            multiplier = (
                (
                    2
                    + stage
                )
                / 2
            )

        else:

            multiplier = (
                2
                / (
                    2
                    + abs(
                        stage
                    )
                )
            )

    return round(
        multiplier
        * 100
    )

def build_battle_details_lines(
    pokemon=None
):

    lines = []

    #
    # Battlefield-wide temporary conditions will eventually be
    # added here.
    #
    # Examples:
    #
    # lines.append("RAIN 3 TURNS")
    # lines.append("SUN 4 TURNS")
    #

    opponent_pokemon = (
        get_battle_side_active_pokemon(
            TEXT_BATTLE_SIDE_1
        )
    )

    opponent_name = str(
        app.opponent_name
        or "OPPONENT"
    ).strip().upper()

    lines.extend(
        get_battle_detail_stat_lines(
            trainer_name=opponent_name,
            pokemon=opponent_pokemon
        )
    )

    opponent_lead = app.opponent_lead
    confusion = getattr(app, "BATTLE_confusion_turns", {})
    if opponent_pokemon is not None and confusion.get(TEXT_BATTLE_SIDE_1, {}).get(opponent_lead, 0) > 0:
        lines.append(f"{opponent_pokemon.nickname.upper()}: CONFUSED")

    player_pokemon = (
        get_battle_side_active_pokemon(
            TEXT_BATTLE_SIDE_0
        )
    )

    player_name = str(
        app.player_name
        or "PLAYER"
    ).strip().upper()

    lines.extend(
        get_battle_detail_stat_lines(
            trainer_name=player_name,
            pokemon=player_pokemon
        )
    )

    player_lead = app.player_lead
    if player_pokemon is not None and confusion.get(TEXT_BATTLE_SIDE_0, {}).get(player_lead, 0) > 0:
        lines.append(f"{player_pokemon.nickname.upper()}: CONFUSED")

    #
    # Future side-specific conditions belong here.
    #
    # Examples:
    #
    # lines.append("OPPONENT REFLECT 4 TURNS")
    # lines.append("PLAYER LIGHT SCREEN 2 TURNS")
    #

    if len(
        lines
    ) == 0:

        lines.append(
            "NO TEMPORARY EFFECTS"
        )

    return lines

def initialize_battle_details():

    app.BATTLE_DETAILS_lines = (
        build_battle_details_lines()
    )

    app.BATTLE_DETAILS_index = 0
    app.BATTLE_DETAILS_scroll = 0

def get_battle_detail_stat_lines(
    trainer_name,
    pokemon
):


    if pokemon is None:


        return []


    trainer_name = str(
        trainer_name
        or "TRAINER"
    ).strip().upper()


    pokemon_name = str(
        pokemon.nickname
        or pokemon.species_name
    ).strip().upper()


    stat_names = (
        ("ATK", "ATK"),
        ("DEF", "DEF"),
        ("SPA", "SPA"),
        ("SPD", "SPD"),
        ("SPE", "SPE"),
        ("ACC", "ACC"),
        ("EVA", "EVA")
    )


    lines = []


    combined_name = (
        f"{trainer_name} "
        f"{pokemon_name}"
    )


    #
    # Ordinary temporary stat modifiers.
    #


    for stat_name, display_name in stat_names:


        try:


            stage = int(
                pokemon.get_stat_modifier(
                    stat_name
                )
            )


        except (
            AttributeError,
            TypeError,
            ValueError
        ):


            stage = 0


        if stage == 0:


            continue


        percentage = (
            get_battle_stage_percentage(
                stat_name,
                stage
            )
        )


        suffix = (
            f" {display_name} "
            f"{percentage}%"
        )


        available_name_characters = max(
            1,
            28
            - len(suffix)
            - 1
        )


        shortened_name = (
            combined_name[
                :available_name_characters
            ].rstrip()
        )


        lines.append(
            f"{shortened_name}{suffix}"
        )


    #
    # Temporary critical-hit rate bonus.
    #
    # Focus Energy grants +2 critical stages.
    # This is separate from ordinary stat modifiers.
    #


    try:


        critical_stage = int(
            getattr(
                pokemon,
                "critical_stage_modifier",
                0
            )
        )


    except (
        TypeError,
        ValueError
    ):


        critical_stage = 0


    if critical_stage > 0:


        suffix = (
            f" CRIT +{critical_stage}"
        )


        available_name_characters = max(
            1,
            28
            - len(suffix)
            - 1
        )


        shortened_name = (
            combined_name[
                :available_name_characters
            ].rstrip()
        )


        lines.append(
            f"{shortened_name}{suffix}"
        )


    return lines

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

def get_battle_stat_display_name(
    stat_name
):

    stat_names = {
        "ATK": "ATTACK",
        "DEF": "DEFENSE",
        "SPA": "SP. ATK",
        "SPD": "SP. DEF",
        "SPE": "SPEED",
        "ACC": "ACCURACY",
        "EVA": "EVASION"
    }

    stat_name = str(
        stat_name
    ).upper()

    return stat_names.get(
        stat_name,
        stat_name
    )

def get_battle_stat_change_text(
    event
):

    stat_name = (
        get_battle_stat_display_name(
            event.get(
                "stat",
                "STAT"
            )
        )
    )

    try:

        requested_stages = int(
            event.get(
                "requested_stages",
                0
            )
        )

    except (
        TypeError,
        ValueError
    ):

        requested_stages = 0

    try:

        applied_stages = int(
            event.get(
                "applied_stages",
                0
            )
        )

    except (
        TypeError,
        ValueError
    ):

        applied_stages = 0

    if applied_stages == 0:

        if requested_stages > 0:

            return (
                f"{stat_name} WON'T\n"
                "GO ANY HIGHER!"
            )

        if requested_stages < 0:

            return (
                f"{stat_name} WON'T\n"
                "GO ANY LOWER!"
            )

        return (
            f"{stat_name} DID NOT CHANGE."
        )

    stage_count = abs(
        applied_stages
    )

    if applied_stages > 0:

        if stage_count == 1:

            return (
                f"{stat_name} ROSE!"
            )

        if stage_count == 2:

            return (
                f"{stat_name}\n"
                "ROSE SHARPLY!"
            )

        return (
            f"{stat_name}\n"
            "ROSE DRASTICALLY!"
        )

    if stage_count == 1:

        return (
            f"{stat_name} FELL!"
        )

    if stage_count == 2:

        return (
            f"{stat_name}\n"
            "FELL SHARPLY!"
        )

    return (
        f"{stat_name}\n"
        "FELL DRASTICALLY!"
    )

def initialize_battle_stat_change_text():


    event = (
        get_current_battle_turn_event()
    )


    app.BATTLE_current_event = (
        event
    )


    if not isinstance(
        event,
        dict
    ):


        start_battle_text(
            ""
        )


        return


    event_type = str(
        event.get(
            "type",
            ""
        )
    ).upper()


    side = (
        event.get(
            "side"
        )
    )


    try:


        pokemon_index = int(
            event.get(
                "pokemon_index"
            )
        )


    except (
        TypeError,
        ValueError
    ):


        pokemon_index = None


    try:


        new_stage = int(
            event.get(
                "new_stage",
                0
            )
        )


    except (
        TypeError,
        ValueError
    ):


        new_stage = 0


    team = (
        get_battle_side_team(
            side
        )
    )


    pokemon = None


    if (
        pokemon_index is not None
        and
        0 <= pokemon_index < len(team)
    ):


        pokemon = (
            team[
                pokemon_index
            ]
        )


    #
    # FOCUS ENERGY / CRITICAL STAGE
    #


    if event_type == "CRITICAL_STAGE_CHANGE":


        applied = bool(
            event.get(
                "applied",
                False
            )
        )


        if pokemon is not None:


            pokemon.critical_stage_modifier = max(
                0,
                min(
                    2,
                    new_stage
                )
            )


        if applied:


            text = (
                "CRITICAL-HIT RATIO ROSE!"
            )


        else:


            text = (
                "BUT IT FAILED!"
            )


        start_battle_text(
            text
        )


        return


    #
    # ORDINARY STAT STAGES
    #


    stat_name = (
        event.get(
            "stat"
        )
    )


    if pokemon is not None:


        try:


            pokemon.set_stat_modifier(
                stat_name,
                new_stage
            )


        except (
            AttributeError,
            TypeError,
            ValueError
        ):


            pass


    start_battle_text(
        get_battle_stat_change_text(
            event
        )
    )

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

        initialize_battle_revealed_information()

        initialize_battle_start(
            old_state
        )

    elif (
        new_state
        == BATTLE_INTRO_PLAYERS_EXIT
    ):

        initialize_battle_intro_players_exit()

    elif (
        new_state
        == BATTLE_INTRO_POKEBALL_THROW
    ):

        initialize_battle_intro_pokeball_throw()

    elif (
        new_state
        == BATTLE_MOVE_TEXT
    ):

        initialize_battle_move_text()

    elif (
        new_state
        == BATTLE_DAMAGE
    ):

        initialize_battle_damage()

    elif (
        new_state
        == BATTLE_FAINT
    ):

        initialize_battle_faint()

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

    elif new_state == BATTLE_SWITCH:

        initialize_battle_switch()

    elif (
        new_state
        == BATTLE_RESULT_TEXT
    ):

        initialize_battle_result_text()

    elif (
        new_state
        == BATTLE_OUTCOME_TEXT
    ):

        initialize_battle_outcome_text()

    elif (
        new_state
        == BATTLE_STAT_CHANGE_TEXT
    ):

        initialize_battle_stat_change_text()

    elif (
        new_state
        == BATTLE_INFO_SELECT
    ):

        initialize_battle_info_select()

    elif (
        new_state
        == BATTLE_DETAILS
    ):

        initialize_battle_details()

    update_music_for_state_change(
        old_state,
        new_state
    )

    app.state = (
        new_state
    )