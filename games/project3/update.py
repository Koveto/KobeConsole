from constants import *
from func import *
from state import *
from save import *
from handle_event import *

def update():

    update_enemy_ai_debug_popup()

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

    elif (
        app.state
        == BATTLE_AI_SELECT_ACTION
    ):

        update_BATTLE_AI_SELECT_ACTION()

    elif (
        app.state
        == BATTLE_RESOLVE_TURN
    ):

        update_BATTLE_RESOLVE_TURN()

    elif (
        app.state
        == BATTLE_PRESENT_NEXT_EVENT
    ):

        update_BATTLE_PRESENT_NEXT_EVENT()

    elif app.state == BATTLE_SWITCH:

        update_BATTLE_SWITCH()

    elif app.state == BATTLE_MOVE_TEXT:

        update_BATTLE_MOVE_TEXT()

    elif app.state == BATTLE_MOVE_ANIMATION:

        update_BATTLE_MOVE_ANIMATION()

    elif app.state == BATTLE_DAMAGE:

        update_BATTLE_DAMAGE()

    elif app.state == BATTLE_FAINT:

        update_BATTLE_FAINT()

    elif app.state == BATTLE_FORCE_SWITCH:

        update_BATTLE_FORCE_SWITCH()

    elif app.state == BATTLE_AI_FORCE_SWITCH:

        update_BATTLE_AI_FORCE_SWITCH()

    elif (
        app.state
        == BATTLE_WAITING_FOR_OPPONENT
    ):

        update_BATTLE_WAITING_FOR_OPPONENT()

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

    elif app.state == BATTLE_RESULT_TEXT:

        update_BATTLE_RESULT_TEXT()

    elif app.state == BATTLE_OUTCOME_TEXT:

        update_BATTLE_OUTCOME_TEXT()

    elif app.state == SINGLE_MENU:

        update_SINGLE_MENU()

    elif (
        app.state
        == BATTLE_STAT_CHANGE_TEXT
    ):

        update_BATTLE_STAT_CHANGE_TEXT()

    elif app.state == BATTLE_DETAILS:

        update_BATTLE_DETAILS()

    elif app.state == SINGLE_MENU_TRAINER:

        update_SINGLE_MENU_TRAINER()

def update_SINGLE_MENU_TRAINER():

    if not app.SINGLE_MENU_TRAINER_browsing:

        app.SINGLE_MENU_TRAINER_hold_direction = 0
        app.SINGLE_MENU_TRAINER_hold_start_time = 0
        app.SINGLE_MENU_TRAINER_repeat_time = 0

        return

    direction = get_options_music_hold_direction()

    if direction == 0:

        app.SINGLE_MENU_TRAINER_hold_direction = 0
        app.SINGLE_MENU_TRAINER_hold_start_time = 0
        app.SINGLE_MENU_TRAINER_repeat_time = 0

        return

    current_time = pygame.time.get_ticks()

    if (
        direction
        != app.SINGLE_MENU_TRAINER_hold_direction
    ):

        app.SINGLE_MENU_TRAINER_hold_direction = direction
        app.SINGLE_MENU_TRAINER_hold_start_time = current_time
        app.SINGLE_MENU_TRAINER_repeat_time = current_time

        return

    held_time = (
        current_time
        - app.SINGLE_MENU_TRAINER_hold_start_time
    )

    since_last_repeat = (
        current_time
        - app.SINGLE_MENU_TRAINER_repeat_time
    )

    if (
        held_time < NUM_MENU_HOLD_INITIAL_DELAY
        or
        since_last_repeat < NUM_MENU_HOLD_REPEAT_DELAY
    ):
        return

    move_single_menu_trainer_selection(
        direction
    )

    app.SINGLE_MENU_TRAINER_repeat_time = current_time

def get_single_menu_trainer_hold_direction():

    keys = pygame.key.get_pressed()

    if keys[pygame.K_LEFT]:
        return -1

    if keys[pygame.K_RIGHT]:
        return 1

    if pygame.joystick.get_count() == 0:
        return 0

    joystick = pygame.joystick.Joystick(0)

    if not joystick.get_init():
        joystick.init()

    if (
        joystick.get_numaxes()
        > CONTROLLER_LEFT_STICK_X_AXIS
    ):

        horizontal_axis = joystick.get_axis(
            CONTROLLER_LEFT_STICK_X_AXIS
        )

        if horizontal_axis < -STICK_PRESS_THRESHOLD:
            return -1

        if horizontal_axis > STICK_PRESS_THRESHOLD:
            return 1

    if IS_LINUX and joystick.get_numhats() > 0:

        hat_x, hat_y = joystick.get_hat(0)

        if hat_x < 0:
            return -1

        if hat_x > 0:
            return 1

    if IS_WINDOWS:

        if (
            joystick.get_numbuttons()
            > CONTROLLER_DPAD_LEFT
            and joystick.get_button(
                CONTROLLER_DPAD_LEFT
            )
        ):
            return -1

        if (
            joystick.get_numbuttons()
            > CONTROLLER_DPAD_RIGHT
            and joystick.get_button(
                CONTROLLER_DPAD_RIGHT
            )
        ):
            return 1

    return 0

def update_enemy_ai_debug_popup():

    battle_debug_states = (
        BATTLE_COMMAND,
        BATTLE_MOVE_SELECT,
        BATTLE_POKEMON_SELECT,
        BATTLE_INFO_SELECT,
        BATTLE_CALCULATOR_SELECT,
        BATTLE_DETAILS
    )

    debug_allowed = (
        app.option_omniscient
        and
        app.state
        in battle_debug_states
        and
        not is_multiplayer_battle()
    )

    button_x_held = (
        is_button_x_held()
    )

    button_y_held = (
        is_button_y_held()
    )

    combo_held = (
        button_x_held
        and
        button_y_held
    )

    if not debug_allowed:

        app.BATTLE_AI_DEBUG_visible = False
        app.BATTLE_AI_DEBUG_analysis = None
        app.BATTLE_AI_DEBUG_page = 0

        app.BATTLE_AI_DEBUG_combo_was_held = (
            combo_held
        )

        app.BATTLE_AI_DEBUG_page_direction = 0
        app.BATTLE_AI_DEBUG_page_hold_start_time = 0
        app.BATTLE_AI_DEBUG_page_changed = False

        return

    #
    # Toggle only when the combination changes from not-held to
    # held.
    #

    if (
        combo_held
        and
        not app.BATTLE_AI_DEBUG_combo_was_held
    ):

        app.BATTLE_AI_DEBUG_visible = (
            not app.BATTLE_AI_DEBUG_visible
        )

        app.BATTLE_AI_DEBUG_page = 0

    app.BATTLE_AI_DEBUG_combo_was_held = (
        combo_held
    )

    #
    # Page-navigation values are retained for compatibility with
    # the existing app object, but the one-page popup does not use
    # them.
    #

    app.BATTLE_AI_DEBUG_page_direction = 0
    app.BATTLE_AI_DEBUG_page_hold_start_time = 0
    app.BATTLE_AI_DEBUG_page_changed = False

    if not app.BATTLE_AI_DEBUG_visible:

        app.BATTLE_AI_DEBUG_analysis = None

        return

    #
    # Recalculate while open so HP, status, stat stages, active
    # Pokemon, learned moves, and switch candidates remain current.
    #
    # This does not select an action or consume the action lottery.
    #

    app.BATTLE_AI_DEBUG_analysis = (
        get_enemy_ai_action_analysis()
    )

def update_BATTLE_STAT_CHANGE_TEXT():

    update_battle_text()

def update_BATTLE_AI_SELECT_ACTION():

    if (
        is_multiplayer_battle()
    ):

        return

    if (
        app.BATTLE_player_pending_action
        is None
    ):

        change_state(
            BATTLE_COMMAND
        )

        return

    if (
        app.BATTLE_opponent_pending_action
        is None
    ):

        app.BATTLE_opponent_pending_action = (
            choose_ai_battle_action()
        )

    if (
        app.BATTLE_opponent_pending_action
        is None
    ):

        return

    turn_resolution = (
        build_battle_turn_resolution(
            app.BATTLE_player_pending_action,
            app.BATTLE_opponent_pending_action
        )
    )

    if turn_resolution is None:

        app.BATTLE_player_pending_action = None
        app.BATTLE_opponent_pending_action = None

        change_state(
            BATTLE_COMMAND
        )

        return

    app.BATTLE_turn_resolution = (
        turn_resolution
    )

    app.BATTLE_turn_actions = (
        turn_resolution[
            "ordered_actions"
        ]
    )

    change_state(
        BATTLE_RESOLVE_TURN
    )

def get_battle_side_team(
    side
):

    if (
        side
        == TEXT_BATTLE_SIDE_0
    ):

        return (
            app.player_team
            or []
        )

    if (
        side
        == TEXT_BATTLE_SIDE_1
    ):

        return (
            app.opponent_team
            or []
        )

    return []


def get_opposing_battle_side(
    side
):

    if (
        side
        == TEXT_BATTLE_SIDE_0
    ):

        return (
            TEXT_BATTLE_SIDE_1
        )

    if (
        side
        == TEXT_BATTLE_SIDE_1
    ):

        return (
            TEXT_BATTLE_SIDE_0
        )

    return None

def get_battle_accuracy_stage_multiplier(
    net_stage
):

    try:

        net_stage = int(
            net_stage
        )

    except (
        TypeError,
        ValueError
    ):

        net_stage = 0

    net_stage = max(
        -6,
        min(
            6,
            net_stage
        )
    )

    if net_stage >= 0:

        return (
            (
                3
                + net_stage
            )
            / 3
        )

    return (
        3
        / (
            3
            + abs(
                net_stage
            )
        )
    )

def roll_battle_move_accuracy(
    attacker,
    defender,
    move
):

    try:

        base_accuracy = int(
            move.accuracy
        )

    except (
        AttributeError,
        TypeError,
        ValueError
    ):

        base_accuracy = 100

    base_accuracy = max(
        0,
        min(
            100,
            base_accuracy
        )
    )

    #
    # An accuracy value of zero means that the move bypasses
    # the standard accuracy check.
    #
    # This applies to self-targeted Status moves and damaging
    # moves such as Swift, Aerial Ace, and Shock Wave.
    #

    if base_accuracy == 0:

        return {
            "hit": True,
            "accuracy": 100,
            "base_accuracy": 0,
            "effective_accuracy": 100,
            "accuracy_roll": None,
            "accuracy_stage": 0,
            "evasion_stage": 0,
            "net_accuracy_stage": 0,
            "accuracy_multiplier": 1.0
        }

    try:

        accuracy_stage = int(
            attacker.get_stat_modifier(
                "ACC"
            )
        )

    except (
        AttributeError,
        TypeError,
        ValueError
    ):

        accuracy_stage = 0

    try:

        evasion_stage = int(
            defender.get_stat_modifier(
                "EVA"
            )
        )

    except (
        AttributeError,
        TypeError,
        ValueError
    ):

        evasion_stage = 0

    accuracy_stage = max(
        -6,
        min(
            6,
            accuracy_stage
        )
    )

    evasion_stage = max(
        -6,
        min(
            6,
            evasion_stage
        )
    )

    net_accuracy_stage = max(
        -6,
        min(
            6,
            accuracy_stage
            - evasion_stage
        )
    )

    accuracy_multiplier = (
        get_battle_accuracy_stage_multiplier(
            net_accuracy_stage
        )
    )

    effective_accuracy = round(
        base_accuracy
        * accuracy_multiplier
    )

    effective_accuracy = max(
        0,
        min(
            100,
            effective_accuracy
        )
    )

    accuracy_roll = (
        random.randint(
            1,
            100
        )
    )

    return {
        "hit": (
            accuracy_roll
            <= effective_accuracy
        ),
        "accuracy": effective_accuracy,
        "base_accuracy": base_accuracy,
        "effective_accuracy": effective_accuracy,
        "accuracy_roll": accuracy_roll,
        "accuracy_stage": accuracy_stage,
        "evasion_stage": evasion_stage,
        "net_accuracy_stage": (
            net_accuracy_stage
        ),
        "accuracy_multiplier": (
            accuracy_multiplier
        )
    }

def get_battle_move_animation(
    move
):

    if (
        move.category
        == "Physical"
    ):

        return (
            "PHYSICAL_LUNGE"
        )

    if (
        move.category
        == "Special"
    ):

        return (
            "SPECIAL_FLASH"
        )

    if (
        move.category
        != "Status"
    ):

        return None

    effects = getattr(
        move,
        "effects",
        []
    )

    if not isinstance(
        effects,
        list
    ):

        return None

    has_self_boost = False
    has_opponent_drop = False

    for effect in effects:

        if not isinstance(
            effect,
            dict
        ):

            continue

        if (
            effect.get(
                "effect"
            )
            != "STAT_STAGE"
        ):

            continue

        effect_target = str(
            effect.get(
                "target",
                ""
            )
        ).upper()

        try:

            stages = int(
                effect.get(
                    "stages",
                    0
                )
            )

        except (
            TypeError,
            ValueError
        ):

            stages = 0

        if (
            effect_target
            == "SELF"
            and
            stages > 0
        ):

            has_self_boost = True

        if (
            effect_target
            == "OPPONENT"
            and
            stages < 0
        ):

            has_opponent_drop = True

    if has_opponent_drop:

        return (
            "DEBUFF"
        )

    if has_self_boost:

        return (
            "BUFF"
        )

    return None

def build_battle_stat_animation_events(
    source_side,
    source_index,
    move_index,
    move,
    stage_events
):

    if not isinstance(
        stage_events,
        list
    ):

        return []

    #
    # Group successful stat changes by:
    #
    # - affected side;
    # - affected Pokemon;
    # - boost or drop direction.
    #
    # Ancient Power therefore produces one BUFF animation containing
    # all five stats, while Superpower produces one DEBUFF animation
    # containing ATK and DEF.
    #

    animation_groups = {}

    for stage_event in stage_events:

        if not isinstance(
            stage_event,
            dict
        ):

            continue

        if (
            stage_event.get(
                "type"
            )
            != "STAT_STAGE_CHANGE"
        ):

            continue

        try:

            applied_stages = int(
                stage_event.get(
                    "applied_stages",
                    0
                )
            )

        except (
            TypeError,
            ValueError
        ):

            applied_stages = 0

        #
        # A capped stat still needs its text event:
        #
        #   ATTACK WON'T GO ANY HIGHER!
        #
        # But it should not play an animation because no stage
        # actually changed.
        #

        if applied_stages == 0:

            continue

        if applied_stages > 0:

            animation_name = (
                "BUFF"
            )

        else:

            animation_name = (
                "DEBUFF"
            )

        target_side = (
            stage_event.get(
                "side"
            )
        )

        try:

            target_index = int(
                stage_event.get(
                    "pokemon_index"
                )
            )

        except (
            TypeError,
            ValueError
        ):

            continue

        stat_name = str(
            stage_event.get(
                "stat",
                ""
            )
        ).upper()

        if stat_name not in (
            "ATK",
            "DEF",
            "SPA",
            "SPD",
            "SPE",
            "ACC",
            "EVA"
        ):

            continue

        group_key = (
            target_side,
            target_index,
            animation_name
        )

        if (
            group_key
            not in animation_groups
        ):

            animation_groups[
                group_key
            ] = []

        if (
            stat_name
            not in animation_groups[
                group_key
            ]
        ):

            animation_groups[
                group_key
            ].append(
                stat_name
            )

    animation_events = []

    for (
        (
            target_side,
            target_index,
            animation_name
        ),
        stat_names
    ) in animation_groups.items():

        animation_events.append(
            {
                "type": "MOVE_ANIMATION",
                "side": target_side,
                "source_side": source_side,
                "pokemon_index": target_index,
                "source_index": source_index,
                "move_index": move_index,
                "move_name": move.name,
                "move_type": move.type,
                "category": move.category,
                "animation": animation_name,
                "stat_names": stat_names,
                "secondary_effect": True
            }
        )

    return animation_events


def roll_battle_move_damage(
    attacker,
    defender,
    move
):

    accuracy_result = (
        roll_battle_move_accuracy(
            attacker,
            defender,
            move
        )
    )

    if not accuracy_result[
        "hit"
    ]:

        return {
            "hit": False,
            "accuracy": (
                accuracy_result[
                    "accuracy"
                ]
            ),
            "base_accuracy": (
                accuracy_result[
                    "base_accuracy"
                ]
            ),
            "effective_accuracy": (
                accuracy_result[
                    "effective_accuracy"
                ]
            ),
            "accuracy_roll": (
                accuracy_result[
                    "accuracy_roll"
                ]
            ),
            "accuracy_stage": (
                 accuracy_result[
                    "accuracy_stage"
                ]
            ),
            "evasion_stage": (
                accuracy_result[
                    "evasion_stage"
                ]
            ),
            "net_accuracy_stage": (
                accuracy_result[
                    "net_accuracy_stage"
                ]
            ),
            "accuracy_multiplier": (
                accuracy_result[
                    "accuracy_multiplier"
                ]
            ),
            "critical_hit": False,
            "critical_stage": 0,
           "critical_chance": 0.0,
            "critical_roll": None,
            "critical_roll_max": None,
            "damage_roll": None,
            "damage": 0
        }

    critical_result = (
        roll_battle_move_critical(
            attacker,
            move
        )
    )

    damage_roll = (
        random.randint(
            85,
            100
        )
    )

    random_multiplier = (
        damage_roll
        / 100
    )

    damage = (
        calculate_damage(
            attacker,
            defender,
            move,
            random_multiplier,
            critical_hit=(
                critical_result[
                    "critical_hit"
                ]
            )
        )
    )

    return {
        "hit": True,
        "accuracy": (
            accuracy_result[
                "accuracy"
            ]
        ),
        "base_accuracy": (
            accuracy_result[
                "base_accuracy"
            ]
        ),
        "effective_accuracy": (
            accuracy_result[
                "effective_accuracy"
            ]
        ),
        "accuracy_roll": (
            accuracy_result[
                "accuracy_roll"
            ]
        ),
        "accuracy_stage": (
            accuracy_result[
                "accuracy_stage"
            ]
        ),
        "evasion_stage": (
            accuracy_result[
                "evasion_stage"
            ]
        ),
        "net_accuracy_stage": (
            accuracy_result[
                "net_accuracy_stage"
            ]
        ),
        "accuracy_multiplier": (
            accuracy_result[
                "accuracy_multiplier"
            ]
        ),
        "critical_hit": (
            critical_result[
                "critical_hit"
            ]
        ),
        "critical_stage": (
            critical_result[
                "critical_stage"
            ]
        ),
        "critical_chance": (
            critical_result[
                "critical_chance"
            ]
        ),
        "critical_roll": (
            critical_result[
                "critical_roll"
            ]
        ),
        "critical_roll_max": (
            critical_result[
                "critical_roll_max"
            ]
        ),
        "damage_roll": damage_roll,
        "damage": damage
    }

def resolve_battle_move_events(
    side,
    opposing_side,
    attacker_index,
    defender_index,
    move_index,
    attacker,
    defender,
    simulated_hp,
    simulated_stat_modifiers,
    simulated_statuses,
    unable_to_act_sides
):

    move = (
        attacker.moves[
            move_index
        ]
    )

    events = [
        {
            "type": "MOVE_TEXT",
            "side": side,
            "pokemon_index": attacker_index,
            "pokemon_name": attacker.nickname,
            "move_index": move_index,
            "move_name": move.name
        }
    ]

    attacker_side_modifiers = (
        simulated_stat_modifiers.get(
            side,
            []
        )
    )

    defender_side_modifiers = (
        simulated_stat_modifiers.get(
            opposing_side,
            []
        )
    )

    if not (
        0
        <= attacker_index
        < len(
            attacker_side_modifiers
        )
        and
        0
        <= defender_index
        < len(
            defender_side_modifiers
        )
    ):

        return events

    simulated_attacker = (
        build_simulated_battle_pokemon(
            attacker,
            attacker_side_modifiers[
                attacker_index
            ]
        )
    )

    simulated_defender = (
        build_simulated_battle_pokemon(
            defender,
            defender_side_modifiers[
                defender_index
            ]
        )
    )

    #
    # Apply the current simulated major statuses to the
    # temporary Pokemon copies.
    #
    # This ensures a status inflicted by the first action
    # is visible when calculating the second action.
    #

    attacker_statuses = (
        simulated_statuses.get(
            side,
            []
        )
    )

    defender_statuses = (
        simulated_statuses.get(
            opposing_side,
            []
        )
    )

    if (
        0 <= attacker_index < len(attacker_statuses)
    ):

        simulated_attacker.status = (
            Pokemon.normalize_status(
                attacker_statuses[attacker_index]
            )
        )

    if (
        0 <= defender_index < len(defender_statuses)
    ):

        simulated_defender.status = (
            Pokemon.normalize_status(
                defender_statuses[defender_index]
            )
        )

    #
    # STATUS MOVE PATH
    #

    if (
        move.category
        == "Status"
    ):

        move_effects = getattr(
            move,
            "effects",
            []
        )

        if not isinstance(
            move_effects,
            list
        ):

            return events

        #
        # Any opponent-targeted stat or major-status effect must
        # pass the move's accuracy check.
        #
        # A move containing only self-targeted effects bypasses the
        # standard accuracy calculation.
        #

        has_opponent_target = any(
            (
                isinstance(
                    effect,
                    dict
                )
                and
                effect.get(
                    "effect"
                )
                in (
                    "STAT_STAGE",
                    "STATUS"
                )
                and
                str(
                    effect.get(
                        "target",
                        ""
                    )
                ).upper()
                == "OPPONENT"
            )
            for effect
            in move_effects
        )

        if has_opponent_target:

            accuracy_result = (
                roll_battle_move_accuracy(
                    simulated_attacker,
                    simulated_defender,
                    move
                )
            )

        else:

            accuracy_result = {
                "hit": True,
                "accuracy": 100,
                "base_accuracy": 0,
                "effective_accuracy": 100,
                "accuracy_roll": None,
                "accuracy_stage": (
                    simulated_attacker.get_stat_modifier(
                        "ACC"
                    )
                ),
                "evasion_stage": (
                    simulated_defender.get_stat_modifier(
                        "EVA"
                    )
                ),
                "net_accuracy_stage": 0,
                "accuracy_multiplier": 1.0
            }

        if not accuracy_result[
            "hit"
        ]:

            events.append(
                {
                    "type": "MISS",
                    "side": side,
                    "target_side": opposing_side,
                    "pokemon_index": attacker_index,
                    "target_index": defender_index,
                    "move_index": move_index,
                    "move_name": move.name,
                    "accuracy": (
                        accuracy_result[
                            "accuracy"
                        ]
                    ),
                    "base_accuracy": (
                        accuracy_result[
                            "base_accuracy"
                        ]
                    ),
                    "effective_accuracy": (
                        accuracy_result[
                            "effective_accuracy"
                        ]
                    ),
                    "accuracy_roll": (
                        accuracy_result[
                            "accuracy_roll"
                        ]
                    ),
                    "accuracy_stage": (
                        accuracy_result[
                            "accuracy_stage"
                        ]
                    ),
                    "evasion_stage": (
                        accuracy_result[
                            "evasion_stage"
                        ]
                    ),
                    "net_accuracy_stage": (
                        accuracy_result[
                            "net_accuracy_stage"
                        ]
                    ),
                    "accuracy_multiplier": (
                        accuracy_result[
                            "accuracy_multiplier"
                        ]
                    )
                }
            )

            return events

        #
        # Resolve temporary stat-stage effects.
        #

        stage_events = (
            resolve_battle_move_stat_effects(
                side=side,
                opposing_side=(
                    opposing_side
                ),
                attacker_index=(
                    attacker_index
                ),
                defender_index=(
                    defender_index
                ),
                move_index=(
                    move_index
                ),
                move=move,
                simulated_stat_modifiers=(
                    simulated_stat_modifiers
                ),
                allow_opponent_effects=True
            )
        )

        #
        # Build the buff or debuff animation for successful stage
        # changes.
        #

        stat_animation_events = (
            build_battle_stat_animation_events(
                source_side=side,
                source_index=(
                    attacker_index
                ),
                move_index=(
                    move_index
                ),
                move=move,
                stage_events=(
                    stage_events
                )
            )
        )

        events.extend(
            stat_animation_events
        )

        events.extend(
            stage_events
        )

        #
        # Resolve major-status effects after any stat-stage effects.
        #
        # Examples:
        #
        # - Thunder Wave applies PARALYSIS to the opponent.
        # - A future self-targeted status move could apply a status
        #   to the move user.
        #

        status_events = (
            resolve_battle_move_status_effects(
                side=side,
                opposing_side=(
                    opposing_side
                ),
                attacker_index=(
                    attacker_index
                ),
                defender_index=(
                    defender_index
                ),
                move_index=(
                    move_index
                ),
                move=move,
                simulated_statuses=(
                    simulated_statuses
                ),
                allow_opponent_effects=True
            )
        )

        events.extend(
            status_events
        )


        critical_stage_events = (
            resolve_battle_critical_stage_effect(
                side=side,
                pokemon_index=attacker_index,
                move_index=move_index,
                move=move,
                simulated_stat_modifiers=(
                    simulated_stat_modifiers
                )
            )
        )


        #
        # Play the existing BUFF animation when the
        # critical-hit bonus successfully increases.
        #
        # Repeated Focus Energy uses should fail
        # without playing the animation.
        #

        for critical_event in critical_stage_events:


            if not critical_event.get(
                "applied",
                False
            ):


                continue


            events.append(
                {
                    "type": "MOVE_ANIMATION",
                    "side": side,
                    "source_side": side,
                    "pokemon_index": attacker_index,
                    "source_index": attacker_index,
                    "move_index": move_index,
                    "move_name": move.name,
                    "move_type": move.type,
                    "category": move.category,
                    "animation": "BUFF",
                    "stat_names": ["CRIT"],
                    "secondary_effect": True
                }
            )


        events.extend(
            critical_stage_events
        )


        # Direct self-healing uses the existing animated HEAL event.
        direct_heal = next(
            (effect for effect in move_effects
             if isinstance(effect, dict)
             and str(effect.get("effect", "")).upper() == "DIRECT_HEAL"
             and str(effect.get("target", "")).upper() == "SELF"),
            None
        )
        if direct_heal is not None:
            hp_before = simulated_hp[side][attacker_index]
            if hp_before >= attacker.hp_max:
                events.append({
                    "type": "HEAL_FAILED", "side": side,
                    "pokemon_index": attacker_index,
                    "pokemon_name": attacker.nickname
                })
            else:
                fraction = float(direct_heal.get("fraction", 0.5))
                recovered = max(1, int(attacker.hp_max * fraction))
                hp_after = min(attacker.hp_max, hp_before + recovered)
                simulated_hp[side][attacker_index] = hp_after
                events.append({
                    "type": "HEAL", "side": side,
                    "pokemon_index": attacker_index,
                    "pokemon_name": attacker.nickname,
                    "move_name": move.name,
                    "amount": hp_after - hp_before,
                    "hp_before": hp_before, "hp_after": hp_after
                })
                events.append({
                    "type": "HEAL_TEXT", "side": side,
                    "pokemon_index": attacker_index,
                    "pokemon_name": attacker.nickname
                })


        return events

    #
    # DAMAGING MOVE PATH
    #

    roll_result = (
        roll_battle_move_damage(
            simulated_attacker,
            simulated_defender,
            move
        )
    )

    if not roll_result[
        "hit"
    ]:

        events.append(
            {
                "type": "MISS",
                "side": side,
                "target_side": opposing_side,
                "pokemon_index": attacker_index,
                "target_index": defender_index,
                "move_index": move_index,
                "move_name": move.name,
                "accuracy": (
                    roll_result[
                        "accuracy"
                    ]
                ),
                "base_accuracy": (
                    roll_result[
                        "base_accuracy"
                    ]
                ),
                "effective_accuracy": (
                    roll_result[
                        "effective_accuracy"
                    ]
                ),
                "accuracy_roll": (
                    roll_result[
                        "accuracy_roll"
                    ]
                ),
                "accuracy_stage": (
                    roll_result[
                        "accuracy_stage"
                    ]
                ),
                "evasion_stage": (
                    roll_result[
                        "evasion_stage"
                    ]
                ),
                "net_accuracy_stage": (
                    roll_result[
                        "net_accuracy_stage"
                    ]
                ),
                "accuracy_multiplier": (
                    roll_result[
                        "accuracy_multiplier"
                    ]
                ),
                "critical_roll": None,
                "critical_hit": False
            }
        )

        return events

    effectiveness = (
        combined_effectiveness(
            move.type,
            defender.species.types
        )
    )

    animation_name = (
        get_battle_move_animation(
            move
        )
    )

    if animation_name is not None:

        events.append(
            {
                "type": "MOVE_ANIMATION",
                "side": side,
                "pokemon_index": attacker_index,
                "move_index": move_index,
                "move_name": move.name,
                "move_type": move.type,
                "category": move.category,
                "animation": animation_name
            }
        )

    hp_before = (
        simulated_hp[
            opposing_side
        ][
            defender_index
        ]
    )

    damage = min(
        hp_before,
        roll_result[
            "damage"
        ]
    )

    hp_after = max(
        0,
        hp_before
        - damage
    )

    simulated_hp[
        opposing_side
    ][
        defender_index
    ] = hp_after

    if effectiveness != 0.0:

        events.append(
            {
                "type": "DAMAGE",
                "side": opposing_side,
                "source_side": side,
                "pokemon_index": defender_index,
                "source_index": attacker_index,
                "move_index": move_index,
                "move_name": move.name,
                "amount": damage,
                "hp_before": hp_before,
                "hp_after": hp_after,
                "effectiveness": effectiveness,
                "damage_roll": (
                    roll_result[
                        "damage_roll"
                    ]
                ),
                "accuracy": (
                    roll_result[
                        "accuracy"
                    ]
                ),
                "base_accuracy": (
                    roll_result[
                        "base_accuracy"
                    ]
                ),
                "effective_accuracy": (
                    roll_result[
                        "effective_accuracy"
                    ]
                ),
                "accuracy_roll": (
                    roll_result[
                        "accuracy_roll"
                    ]
                ),
                "accuracy_stage": (
                    roll_result[
                        "accuracy_stage"
                    ]
                ),
                "evasion_stage": (
                    roll_result[
                        "evasion_stage"
                    ]
                ),
                "net_accuracy_stage": (
                    roll_result[
                        "net_accuracy_stage"
                    ]
                ),
                "accuracy_multiplier": (
                    roll_result[
                        "accuracy_multiplier"
                    ]
                ),
                "critical_roll": (
                    roll_result[
                        "critical_roll"
                    ]
                ),
                "critical_hit": (
                    roll_result[
                        "critical_hit"
                    ]
                )
            }
        )

        if roll_result[
            "critical_hit"
        ]:

            events.append(
                {
                    "type": "CRITICAL_HIT",
                    "side": side,
                    "target_side": opposing_side,
                    "pokemon_index": attacker_index,
                    "target_index": defender_index,
                    "move_index": move_index,
                    "move_name": move.name,
                    "critical_roll": (
                        roll_result[
                            "critical_roll"
                        ]
                    )
                }
            )

    if effectiveness != 1.0:

        events.append(
            {
                "type": "EFFECTIVENESS",
                "side": side,
                "target_side": opposing_side,
                "pokemon_index": attacker_index,
                "target_index": defender_index,
                "move_index": move_index,
                "move_name": move.name,
                "effectiveness": effectiveness
            }
        )

    # Drain healing is resolved by the authoritative turn simulation.
    # Use actual HP removed from the defender, not uncapped damage.
    drain_effect = next(
        (
            effect for effect in getattr(move, "effects", [])
            if str(effect.get("effect", "")).upper() == "DRAIN"
        ),
        None
    )

    if drain_effect is not None and damage > 0 and effectiveness != 0.0:
        attacker_hp_before = simulated_hp[side][attacker_index]
        heal_fraction = float(drain_effect.get("fraction", 0.5))
        raw_healing = max(1, int(damage * heal_fraction))
        attacker_hp_after = min(
            attacker.hp_max,
            attacker_hp_before + raw_healing
        )
        if attacker_hp_after > attacker_hp_before:
            simulated_hp[side][attacker_index] = attacker_hp_after
            events.append({
                "type": "HEAL",
                "side": side,
                "pokemon_index": attacker_index,
                "pokemon_name": attacker.nickname,
                "move_name": move.name,
                "amount": attacker_hp_after - attacker_hp_before,
                "hp_before": attacker_hp_before,
                "hp_after": attacker_hp_after
            })

            events.append({
                "type": "HEAL_TEXT",
                "side": side,
                "pokemon_index": attacker_index,
                "pokemon_name": attacker.nickname
            })

    #
    # A frozen target thaws after taking damage from a damaging
    # Fire-type move.
    #
    # The thaw event appears after the damage/effectiveness
    # presentation and before secondary effects or fainting.
    #

    thaw_event = (
        resolve_battle_fire_hit_thaw(
            target_side=opposing_side,
            target_index=defender_index,
            target_pokemon=defender,
            move=move,
            effectiveness=effectiveness,
            damage=damage,
            simulated_statuses=(
                simulated_statuses
            )
        )
    )

    if thaw_event is not None:

        events.append(
            thaw_event
        )

    #
    # POST-DAMAGE EFFECTS
    #
    # No secondary effects occur when the move has zero type
    # effectiveness.
    #

    if effectiveness != 0.0:

        #
        # Resolve temporary stat-stage effects.
        #
        # Opponent-targeted effects do not apply after the opponent
        # faints. Self-targeted effects can still apply.
        #

        stage_events = (
            resolve_battle_move_stat_effects(
                side=side,
                opposing_side=(
                    opposing_side
                ),
                attacker_index=(
                    attacker_index
                ),
                defender_index=(
                    defender_index
                ),
                move_index=(
                    move_index
                ),
                move=move,
                simulated_stat_modifiers=(
                    simulated_stat_modifiers
                ),
                allow_opponent_effects=(
                    hp_after
                    > 0
                )
            )
        )

        stat_animation_events = (
            build_battle_stat_animation_events(
                source_side=side,
                source_index=(
                    attacker_index
                ),
                move_index=(
                    move_index
                ),
                move=move,
                stage_events=(
                    stage_events
                )
            )
        )

        events.extend(
            stat_animation_events
        )

        events.extend(
            stage_events
        )

        #
        # Resolve major-status side effects.
        #
        # For an opponent-targeted effect, the target must still be
        # conscious after damage. A self-targeted status effect can
        # still apply after the target is knocked out.
        #

        status_events = (
            resolve_battle_move_status_effects(
                side=side,
                opposing_side=(
                    opposing_side
                ),
                attacker_index=(
                    attacker_index
                ),
                defender_index=(
                    defender_index
                ),
                move_index=(
                    move_index
                ),
                move=move,
                simulated_statuses=(
                    simulated_statuses
                ),
                allow_opponent_effects=(
                    hp_after
                    > 0
                )
            )
        )

        events.extend(
            status_events
        )

    if hp_after <= 0:

        unable_to_act_sides.add(
            opposing_side
        )

        events.append(
            {
                "type": "FAINT",
                "side": opposing_side,
                "pokemon_index": defender_index,
                "pokemon_name": defender.nickname
            }
        )

    return events

def resolve_battle_fire_hit_thaw(
    target_side,
    target_index,
    target_pokemon,
    move,
    effectiveness,
    damage,
    simulated_statuses
):

    if (
        target_pokemon is None
        or
        move is None
    ):

        return None

    if (
        move.category
        not in (
            "Physical",
            "Special"
        )
    ):

        return None

    if (
        str(
            move.type
        ).strip().upper()
        != "FIRE"
    ):

        return None

    if effectiveness == 0.0:

        return None

    if damage <= 0:

        return None

    side_statuses = (
        simulated_statuses.get(
            target_side,
            []
        )
    )

    if not (
        0
        <= target_index
        < len(
            side_statuses
        )
    ):

        return None

    target_status = (
        Pokemon.normalize_status(
            side_statuses[
                target_index
            ]
        )
    )

    if target_status != "FREEZE":

        return None

    side_statuses[
        target_index
    ] = None

    return {
        "type": "THAW_OUT",
        "side": target_side,
        "pokemon_index": target_index,
        "pokemon_name": (
            target_pokemon.nickname
        ),
        "old_status": "FREEZE",
        "new_status": None,
        "cause": "FIRE_DAMAGE",
        "move_name": move.name
    }

def resolve_battle_turn(
    turn_resolution
):

    if not isinstance(
        turn_resolution,
        dict
    ):

        return None

    ordered_actions = (
        turn_resolution.get(
            "ordered_actions"
        )
    )

    if not isinstance(
        ordered_actions,
        list
    ):

        return None

    side_0_team = (
        get_battle_side_team(
            TEXT_BATTLE_SIDE_0
        )
    )

    side_1_team = (
        get_battle_side_team(
            TEXT_BATTLE_SIDE_1
        )
    )

    side_0_lead = (
        app.player_lead
    )

    if side_0_lead is None:

        side_0_lead = 0

    side_1_lead = (
        app.opponent_lead
    )

    if side_1_lead is None:

        side_1_lead = 0

    current_leads = {
        TEXT_BATTLE_SIDE_0: side_0_lead,
        TEXT_BATTLE_SIDE_1: side_1_lead
    }

    simulated_hp = {
        TEXT_BATTLE_SIDE_0: [
            pokemon.hp_current
            for pokemon
            in side_0_team
        ],
        TEXT_BATTLE_SIDE_1: [
            pokemon.hp_current
            for pokemon
            in side_1_team
        ]
    }

    simulated_stat_modifiers = (
        build_simulated_battle_stat_modifiers(
            side_0_team,
            side_1_team
        )
    )

    simulated_statuses = (
        build_simulated_battle_statuses(
            side_0_team,
            side_1_team
        )
    )

    existing_confusion = getattr(app, "BATTLE_confusion_turns", {})
    simulated_confusion = {
        TEXT_BATTLE_SIDE_0: dict(existing_confusion.get(TEXT_BATTLE_SIDE_0, {})),
        TEXT_BATTLE_SIDE_1: dict(existing_confusion.get(TEXT_BATTLE_SIDE_1, {}))
    }

    simulated_bad_poison_counters = {
        TEXT_BATTLE_SIDE_0: [],
        TEXT_BATTLE_SIDE_1: []
    }

    for pokemon in side_0_team:

        try:

            counter = int(
                getattr(
                    pokemon,
                    "bad_poison_counter",
                    0
                )
            )

        except (
            TypeError,
            ValueError
        ):

            counter = 0

        simulated_bad_poison_counters[
            TEXT_BATTLE_SIDE_0
        ].append(
            max(
                0,
                min(
                    15,
                    counter
                )
            )
        )

    for pokemon in side_1_team:

        try:

            counter = int(
                getattr(
                    pokemon,
                    "bad_poison_counter",
                    0
                )
            )

        except (
            TypeError,
            ValueError
        ):

            counter = 0

        simulated_bad_poison_counters[
            TEXT_BATTLE_SIDE_1
        ].append(
            max(
                0,
                min(
                    15,
                    counter
                )
            )
        )

    simulated_sleep_counters = (
        build_simulated_battle_sleep_counters(
            side_0_team,
            side_1_team
        )
    )

    unable_to_act_sides = set()
    # Flinch belongs to this resolved turn only, never to saved Pokemon.
    flinched_sides = {}
    events = []
    for ordered_index, ordered_entry in enumerate(ordered_actions):

        if not isinstance(
            ordered_entry,
            dict
        ):

            continue

        side = (
            ordered_entry.get(
                "side"
            )
        )

        action = (
            ordered_entry.get(
                "action"
            )
        )

        if (
            side
            not in (
                TEXT_BATTLE_SIDE_0,
                TEXT_BATTLE_SIDE_1
            )
            or
            not isinstance(
                action,
                dict
            )
        ):

            continue

        action_type = (
            action.get(
                "type"
            )
        )

        team = (
            get_battle_side_team(
                side
            )
        )

        opposing_side = (
            get_opposing_battle_side(
                side
            )
        )

        opposing_team = (
            get_battle_side_team(
                opposing_side
            )
        )

        if action_type == "SWITCH":

            try:

                new_index = int(
                    action.get(
                        "pokemon_index"
                    )
                )

            except (
                TypeError,
                ValueError
            ):

                continue

            if not (
                0
                <= new_index
                < len(
                    team
                )
            ):

                continue

            old_index = (
                current_leads[
                    side
                ]
            )

            if (
                new_index
                == old_index
                or
                simulated_hp[
                    side
                ][
                    new_index
                ]
                <= 0
            ):

                continue

            events.append(
                {
                    "type": "SWITCH",
                    "side": side,
                    "from_index": old_index,
                    "to_index": new_index,
                    "pokemon_name": (
                        team[
                            new_index
                        ].nickname
                    ),
                    "reset_bad_poison_counter": True,
                    "bad_poison_counter_after": 0
                }
            )

            if simulated_confusion[side].pop(old_index, 0) > 0:
                events.append({
                    "type": "CONFUSION_SET",
                    "side": side,
                    "pokemon_index": old_index,
                    "turns": 0
                })

            reset_simulated_stat_modifiers(
                simulated_stat_modifiers,
                side,
                old_index
            )

            side_bad_poison_counters = (
                simulated_bad_poison_counters.get(
                    side,
                    []
                )
            )

            if (
                0
                <= old_index
                < len(
                    side_bad_poison_counters
                )
            ):

                side_bad_poison_counters[
                    old_index
                ] = 0

            current_leads[
                side
            ] = new_index

            unable_to_act_sides.discard(
                side
            )

            continue

        if action_type != "MOVE":
            continue
        attacker_index = (
            current_leads[
                side
            ]
        )

        defender_index = (
            current_leads[
                opposing_side
            ]
        )

        if side in unable_to_act_sides:

            events.append(
                {
                    "type": "ACTION_SKIPPED",
                    "side": side,
                    "reason": "FAINTED",
                    "pokemon_index": attacker_index
                }
            )

            continue

        if not (
            0
            <= attacker_index
            < len(
                team
            )
            and
            0
            <= defender_index
            < len(
                opposing_team
            )
        ):

            continue

        if (
            simulated_hp[
                side
            ][
                attacker_index
            ]
            <= 0
        ):

            unable_to_act_sides.add(
                side
            )

            events.append(
                {
                    "type": "ACTION_SKIPPED",
                    "side": side,
                    "reason": "FAINTED",
                    "pokemon_index": attacker_index
                }
            )

            continue

        try:

            move_index = int(
                action.get(
                    "move_index"
                )
            )

        except (
            TypeError,
            ValueError
        ):

            continue

        attacker = (
            team[
                attacker_index
            ]
        )

        defender = (
            opposing_team[
                defender_index
            ]
        )

        if not (
            0
            <= move_index
            < len(
                attacker.moves
            )
        ):
            continue
        # Fake Out is usable only on the first turn of an entry.
        if (
            attacker.moves[move_index].name == "Fake Out"
            and not getattr(app, "BATTLE_fake_out_eligible", {}).get(side, False)
        ):
            events.append({
                "type": "ACTION_SKIPPED",
                "side": side,
                "reason": "FAKE_OUT_FAILED",
                "pokemon_index": attacker_index,
                "pokemon_name": attacker.nickname,
                "move_index": move_index,
                "move_name": "Fake Out"
            })
            continue
        # Flinch takes precedence over other action-blocking checks.
        # Do not consume a sleep counter or a paralysis/thaw roll.
        flinch_data = flinched_sides.pop(side, None)
        if flinch_data is not None:
            events.append(
                {
                    "type": "ACTION_SKIPPED",
                    "side": side,
                    "reason": "FLINCH",
                    "pokemon_index": attacker_index,
                    "pokemon_name": attacker.nickname,
                    "move_index": move_index,
                    "move_name": attacker.moves[move_index].name,
                    "effect_chance": flinch_data["chance"],
                    "effect_roll": flinch_data["roll"]
                }
            )
            continue
        side_statuses = (
            simulated_statuses.get(
                side,
                []
            )
        )

        side_sleep_counters = (
            simulated_sleep_counters.get(
                side,
                []
            )
        )

        attacker_status = None

        if (
            0
            <= attacker_index
            < len(
                side_statuses
            )
        ):

            attacker_status = (
                Pokemon.normalize_status(
                    side_statuses[
                        attacker_index
                    ]
                )
            )

        #
        # SLEEP
        #
        # Each successful sleeping turn consumes one counter and
        # prevents the selected move.
        #
        # Once the counter is already zero on a later turn, the
        # Pokemon wakes and immediately executes its selected move.
        #

        if attacker_status == "SLEEP":

            if (
                0
                <= attacker_index
                < len(
                    side_sleep_counters
                )
            ):

                try:

                    sleep_turns_before = int(
                        side_sleep_counters[
                            attacker_index
                        ]
                    )

                except (
                    TypeError,
                    ValueError
                ):

                    sleep_turns_before = 0

            else:

                sleep_turns_before = 0

            sleep_turns_before = max(
                0,
                min(
                    3,
                    sleep_turns_before
                )
            )

            if sleep_turns_before > 0:

                sleep_turns_after = max(
                    0,
                    sleep_turns_before
                    - 1
                )

                if (
                    0
                    <= attacker_index
                    < len(
                        side_sleep_counters
                    )
                ):

                    side_sleep_counters[
                        attacker_index
                    ] = sleep_turns_after

                events.append(
                    {
                        "type": "ACTION_SKIPPED",
                        "side": side,
                        "reason": "SLEEP",
                        "pokemon_index": attacker_index,
                        "pokemon_name": attacker.nickname,
                        "move_index": move_index,
                        "move_name": (
                            attacker.moves[
                                move_index
                            ].name
                        ),
                        "status": "SLEEP",
                        "sleep_turns_before": (
                            sleep_turns_before
                        ),
                        "sleep_turns_after": (
                            sleep_turns_after
                        )
                    }
                )

                continue

            side_statuses[
                attacker_index
            ] = None

            if (
                0
                <= attacker_index
                < len(
                    side_sleep_counters
                )
            ):

                side_sleep_counters[
                    attacker_index
                ] = 0

            events.append(
                {
                    "type": "WAKE_UP",
                    "side": side,
                    "pokemon_index": attacker_index,
                    "pokemon_name": attacker.nickname,
                    "old_status": "SLEEP",
                    "new_status": None,
                    "sleep_turns_before": 0,
                    "sleep_turns_after": 0
                }
            )

            attacker_status = None

        #
        # FREEZE
        #
        # Flame Wheel, Sacred Fire, and any future move carrying
        # thaws_user_if_frozen bypass the normal thaw roll.
        #
        # The user thaws first and then executes the selected move
        # during the same turn.
        #

        if attacker_status == "FREEZE":

            selected_move = (
                attacker.moves[
                    move_index
                ]
            )

            thaws_user_if_frozen = bool(
                getattr(
                    selected_move,
                    "thaws_user_if_frozen",
                    False
                )
            )

            if thaws_user_if_frozen:

                side_statuses[
                    attacker_index
                ] = None

                events.append(
                    {
                        "type": "THAW_OUT",
                        "side": side,
                        "pokemon_index": (
                            attacker_index
                        ),
                        "pokemon_name": (
                            attacker.nickname
                        ),
                        "old_status": "FREEZE",
                        "new_status": None,
                        "cause": "SELF_THAW_MOVE",
                        "move_index": move_index,
                        "move_name": (
                            selected_move.name
                        ),
                        "thaw_chance": 100,
                        "thaw_roll": None
                    }
                )

                attacker_status = None

            else:

                thaw_roll = (
                    random.randint(
                        1,
                        100
                    )
                )

                if thaw_roll <= 20:

                    side_statuses[
                        attacker_index
                    ] = None

                    events.append(
                        {
                            "type": "THAW_OUT",
                            "side": side,
                            "pokemon_index": (
                                attacker_index
                            ),
                            "pokemon_name": (
                                attacker.nickname
                            ),
                            "old_status": "FREEZE",
                            "new_status": None,
                            "cause": "NATURAL_THAW",
                            "thaw_chance": 20,
                            "thaw_roll": thaw_roll
                        }
                    )

                    attacker_status = None

                else:

                    events.append(
                        {
                            "type": "ACTION_SKIPPED",
                            "side": side,
                            "reason": "FREEZE",
                            "pokemon_index": (
                                attacker_index
                            ),
                            "pokemon_name": (
                                attacker.nickname
                            ),
                            "move_index": move_index,
                            "move_name": (
                                selected_move.name
                            ),
                            "status": "FREEZE",
                            "thaw_chance": 20,
                            "thaw_roll": thaw_roll
                        }
                    )

                    continue

        #
        # PARALYSIS
        #

        if attacker_status == "PARALYSIS":

            paralysis_roll = (
                random.randint(
                    1,
                    100
                )
            )

            if paralysis_roll <= 25:

                events.append(
                    {
                        "type": "ACTION_SKIPPED",
                        "side": side,
                        "reason": "PARALYSIS",
                        "pokemon_index": attacker_index,
                        "pokemon_name": attacker.nickname,
                        "move_index": move_index,
                        "move_name": (
                            attacker.moves[
                                move_index
                            ].name
                        ),
                        "status": "PARALYSIS",
                        "status_chance": 25,
                        "status_roll": paralysis_roll
                    }
                )

                continue

        # Confusion is checked after major statuses and flinch.
        turns = simulated_confusion[side].get(attacker_index, 0)
        if turns > 0:
            if turns == 1:
                simulated_confusion[side].pop(attacker_index, None)
                events.append({
                    "type": "CONFUSION_SET", "side": side,
                    "pokemon_index": attacker_index, "turns": 0
                })
                events.append({
                    "type": "CONFUSION_END", "side": side,
                    "pokemon_index": attacker_index,
                    "pokemon_name": attacker.nickname
                })
            else:
                simulated_confusion[side][attacker_index] = turns - 1
                events.append({
                    "type": "CONFUSION_SET", "side": side,
                    "pokemon_index": attacker_index, "turns": turns - 1
                })
                events.append({
                    "type": "CONFUSION_TEXT", "side": side,
                    "pokemon_index": attacker_index,
                    "pokemon_name": attacker.nickname
                })
                if random.randint(1, 3) == 1:
                    stats = build_simulated_battle_pokemon(
                        attacker, simulated_stat_modifiers[side][attacker_index]
                    )
                    attack = max(1, int(stats.attack))
                    defense = max(1, int(stats.defense))
                    level = max(1, int(stats.level))
                    base = (((2 * level / 5 + 2) * 40 * attack / defense) / 50) + 2
                    rolled = max(1, int(base * random.randint(85, 100) / 100))
                    hp_before = simulated_hp[side][attacker_index]
                    damage = min(hp_before, rolled)
                    hp_after = hp_before - damage
                    simulated_hp[side][attacker_index] = hp_after
                    events.append({
                        "type": "CONFUSION_HURT", "side": side,
                        "pokemon_index": attacker_index,
                        "pokemon_name": attacker.nickname
                    })
                    events.append({
                        "type": "DAMAGE", "side": side, "source_side": side,
                        "pokemon_index": attacker_index,
                        "source_index": attacker_index,
                        "move_index": move_index,
                        "move_name": "CONFUSION",
                        "amount": damage, "hp_before": hp_before,
                        "hp_after": hp_after, "effectiveness": 1.0,
                        "confusion_self_damage": True
                    })
                    if hp_after <= 0:
                        unable_to_act_sides.add(side)
                        events.append({
                            "type": "FAINT", "side": side,
                            "pokemon_index": attacker_index,
                            "pokemon_name": attacker.nickname
                        })
                    continue

        move_events = (
            resolve_battle_move_events(
                side=side,
                opposing_side=opposing_side,
                attacker_index=attacker_index,
                defender_index=defender_index,
                move_index=move_index,
                attacker=attacker,
                defender=defender,
                simulated_hp=simulated_hp,
                simulated_stat_modifiers=(
                    simulated_stat_modifiers
                ),
                simulated_statuses=(
                    simulated_statuses
                ),
                unable_to_act_sides=(
                    unable_to_act_sides
                )
            )
        )

        #
        # Copy newly generated sleep durations into the simulated
        # battle state immediately.
        #
        # This lets a faster sleep move stop the slower target from
        # acting during the same resolved turn.
        #

        for move_event in move_events:

            if not isinstance(
                move_event,
                dict
            ):

                continue

            if (
                str(
                    move_event.get(
                        "type",
                        ""
                    )
                ).upper()
                != "STATUS_CHANGE"
            ):

                continue

            if not move_event.get(
                "applied",
                False
            ):

                continue

            new_status = (
                Pokemon.normalize_status(
                    move_event.get(
                        "new_status"
                    )
                )
            )

            if new_status != "SLEEP":

                continue

            sleep_side = (
                move_event.get(
                    "side"
                )
            )

            try:

                sleep_index = int(
                    move_event.get(
                        "pokemon_index"
                    )
                )

                sleep_turns = int(
                    move_event.get(
                        "sleep_turns_after",
                        move_event.get(
                            "sleep_duration",
                            1
                        )
                    )
                )

            except (
                TypeError,
                ValueError
            ):

                continue

            sleep_turns = max(
                1,
                min(
                    3,
                    sleep_turns
                )
            )

            sleep_side_counters = (
                simulated_sleep_counters.get(
                    sleep_side,
                    []
                )
            )

            if (
                0
                <= sleep_index
                < len(
                    sleep_side_counters
                )
            ):

                sleep_side_counters[
                    sleep_index
                ] = sleep_turns

        # Volatile confusion effects are resolved by the authority.
        # A miss or immunity must never inflict confusion.
        selected_move = attacker.moves[move_index]
        missed = any(e.get("type") == "MISS" for e in move_events)
        damaging = selected_move.category != "Status"
        connected = not missed and (
            not damaging or any(
                e.get("type") == "DAMAGE"
                and e.get("side") == opposing_side
                and e.get("amount", 0) > 0
                for e in move_events
            )
        )
        if connected and simulated_hp[opposing_side][defender_index] > 0:
            for effect in getattr(selected_move, "effects", []):
                if not isinstance(effect, dict) or str(effect.get("effect", "")).upper() != "CONFUSION":
                    continue
                target_side = side if str(effect.get("target", "")).upper() == "SELF" else opposing_side
                target_index = attacker_index if target_side == side else defender_index
                target = attacker if target_side == side else defender
                if simulated_confusion[target_side].get(target_index, 0) > 0:
                    move_events.append({
                        "type": "CONFUSION_FAILED", "side": target_side,
                        "pokemon_index": target_index,
                        "pokemon_name": target.nickname
                    })
                    continue
                chance = max(0, min(100, int(effect.get("chance", 100))))
                if random.randint(1, 100) <= chance:
                    duration = random.randint(2, 5)
                    simulated_confusion[target_side][target_index] = duration
                    move_events.append({
                        "type": "CONFUSION_SET", "side": target_side,
                        "pokemon_index": target_index, "turns": duration
                    })
                    move_events.append({
                        "type": "CONFUSION_APPLIED", "side": target_side,
                        "pokemon_index": target_index,
                        "pokemon_name": target.nickname
                    })

        # A flinch roll is made by the battle authority only after
        # a damaging move actually hits a conscious target.
        # It cannot affect a Pokemon that already took its action.
        selected_move = attacker.moves[move_index]
        pending_opponent_move = any(
            isinstance(later_entry, dict)
            and later_entry.get("side") == opposing_side
            and isinstance(later_entry.get("action"), dict)
            and later_entry["action"].get("type") == "MOVE"
            for later_entry in ordered_actions[ordered_index + 1:]
        )
        landed_damage = any(
            isinstance(move_event, dict)
            and move_event.get("type") == "DAMAGE"
            and move_event.get("side") == opposing_side
            and move_event.get("pokemon_index") == defender_index
            and move_event.get("amount", 0) > 0
            for move_event in move_events
        )
        if (
            pending_opponent_move
            and landed_damage
            and simulated_hp[opposing_side][defender_index] > 0
            and opposing_side not in flinched_sides
        ):
            for effect in getattr(selected_move, "effects", []):
                if not isinstance(effect, dict):
                    continue
                if (
                    str(effect.get("effect", "")).upper() != "FLINCH"
                    or str(effect.get("target", "")).upper() != "OPPONENT"
                ):
                    continue
                try:
                    chance = int(effect.get("chance", 0))
                except (TypeError, ValueError):
                    chance = 0
                chance = max(0, min(100, chance))
                if chance == 0:
                    continue
                roll = random.randint(1, 100)
                if roll <= chance:
                    flinched_sides[opposing_side] = {
                        "chance": chance,
                        "roll": roll
                    }
                break
        events.extend(
            move_events
        )
    status_damage_events = (
        resolve_battle_end_of_turn_poison(
            current_leads=current_leads,
            simulated_hp=simulated_hp,
            simulated_statuses=simulated_statuses,
            simulated_bad_poison_counters=(
                simulated_bad_poison_counters
            ),
            unable_to_act_sides=unable_to_act_sides
        )
    )

    events.extend(
        status_damage_events
    )

    side_0_hp = (
        simulated_hp[
            TEXT_BATTLE_SIDE_0
        ]
    )

    side_1_hp = (
        simulated_hp[
            TEXT_BATTLE_SIDE_1
        ]
    )

    side_0_all_fainted = (
        len(
            side_0_hp
        )
        == 0
        or
        all(
            hp <= 0
            for hp
            in side_0_hp
        )
    )

    side_1_all_fainted = (
        len(
            side_1_hp
        )
        == 0
        or
        all(
            hp <= 0
            for hp
            in side_1_hp
        )
    )

    battle_result = None

    if (
        side_0_all_fainted
        and
        side_1_all_fainted
    ):

        battle_result = "DRAW"

    elif side_0_all_fainted:

        battle_result = (
            TEXT_BATTLE_SIDE_1
        )

    elif side_1_all_fainted:

        battle_result = (
            TEXT_BATTLE_SIDE_0
        )

    events.append(
        {
            "type": "TURN_COMPLETE"
        }
    )

    return {
        "version": (
            turn_resolution.get(
                "version",
                1
            )
        ),
        "actions": (
            turn_resolution.get(
                "actions",
                {}
            )
        ),
        "ordered_actions": ordered_actions,
        "events": events,
        "state_after": {
            "leads": {
                TEXT_BATTLE_SIDE_0: (
                    current_leads[
                        TEXT_BATTLE_SIDE_0
                    ]
                ),
                TEXT_BATTLE_SIDE_1: (
                    current_leads[
                        TEXT_BATTLE_SIDE_1
                    ]
                )
            },
            "hp": {
                TEXT_BATTLE_SIDE_0: (
                    simulated_hp[
                        TEXT_BATTLE_SIDE_0
                    ]
                ),
                TEXT_BATTLE_SIDE_1: (
                    simulated_hp[
                        TEXT_BATTLE_SIDE_1
                    ]
                )
            },
            "stat_modifiers": (
                simulated_stat_modifiers
            ),
            "statuses": simulated_statuses,
            "bad_poison_counters": (
                simulated_bad_poison_counters
            ),
            "sleep_counters": (
                simulated_sleep_counters
            )
        },
        "battle_result": battle_result,
        "complete": True
    }

def build_simulated_battle_sleep_counters(
    side_0_team,
    side_1_team
):

    simulated_sleep_counters = {
        TEXT_BATTLE_SIDE_0: [],
        TEXT_BATTLE_SIDE_1: []
    }

    for pokemon in side_0_team:

        try:

            sleep_turns = int(
                getattr(
                    pokemon,
                    "sleep_turns_remaining",
                    0
                )
            )

        except (
            TypeError,
            ValueError
        ):

            sleep_turns = 0

        simulated_sleep_counters[
            TEXT_BATTLE_SIDE_0
        ].append(
            max(
                0,
                min(
                    3,
                    sleep_turns
                )
            )
        )

    for pokemon in side_1_team:

        try:

            sleep_turns = int(
                getattr(
                    pokemon,
                    "sleep_turns_remaining",
                    0
                )
            )

        except (
            TypeError,
            ValueError
        ):

            sleep_turns = 0

        simulated_sleep_counters[
            TEXT_BATTLE_SIDE_1
        ].append(
            max(
                0,
                min(
                    3,
                    sleep_turns
                )
            )
        )

    return simulated_sleep_counters

def resolve_battle_end_of_turn_poison(
    current_leads,
    simulated_hp,
    simulated_statuses,
    simulated_bad_poison_counters,
    unable_to_act_sides
):

    events = []

    for side in (
        TEXT_BATTLE_SIDE_0,
        TEXT_BATTLE_SIDE_1
    ):

        team = (
            get_battle_side_team(
                side
            )
        )

        try:

            pokemon_index = int(
                current_leads[
                    side
                ]
            )

        except (
            KeyError,
            TypeError,
            ValueError
        ):

            continue

        if not (
            0
            <= pokemon_index
            < len(
                team
            )
        ):

            continue

        side_hp = (
            simulated_hp.get(
                side,
                []
            )
        )

        side_statuses = (
            simulated_statuses.get(
                side,
                []
            )
        )

        side_bad_poison_counters = (
            simulated_bad_poison_counters.get(
                side,
                []
            )
        )

        if not (
            0
            <= pokemon_index
            < len(
                side_hp
            )
            and
            0
            <= pokemon_index
            < len(
                side_statuses
            )
            and
            0
            <= pokemon_index
            < len(
                side_bad_poison_counters
            )
        ):

            continue

        try:

            hp_before = int(
                side_hp[
                    pokemon_index
                ]
            )

        except (
            TypeError,
            ValueError
        ):

            continue

        if hp_before <= 0:

            continue

        status = (
            Pokemon.normalize_status(
                side_statuses[
                    pokemon_index
                ]
            )
        )

        if status not in (
            "POISON",
            "BAD_POISON",
            "BURN"
        ):

            continue

        pokemon = (
            team[
                pokemon_index
            ]
        )

        bad_poison_counter_before = None
        bad_poison_counter_after = None

        if status == "POISON":

            status_damage = max(
                1,
                math.floor(
                    pokemon.hp_max
                    / 8
                )
            )

        elif status == "BURN":

            status_damage = max(
                1,
                math.floor(
                    pokemon.hp_max
                    / 16
                )
            )

        else:

            try:

                bad_poison_counter_before = int(
                    side_bad_poison_counters[
                        pokemon_index
                    ]
                )

            except (
                TypeError,
                ValueError
            ):

                bad_poison_counter_before = 0

            bad_poison_counter_before = max(
                0,
                min(
                    15,
                    bad_poison_counter_before
                )
            )

            bad_poison_counter_after = min(
                15,
                bad_poison_counter_before
                + 1
            )

            side_bad_poison_counters[
                pokemon_index
            ] = (
                bad_poison_counter_after
            )

            status_damage = max(
                1,
                math.floor(
                    (
                        pokemon.hp_max
                        * bad_poison_counter_after
                    )
                    / 16
                )
            )

        status_damage = min(
            hp_before,
            status_damage
        )

        hp_after = max(
            0,
            hp_before
            - status_damage
        )

        side_hp[
            pokemon_index
        ] = hp_after

        damage_event = {
            "type": "DAMAGE",
            "side": side,
            "pokemon_index": pokemon_index,
            "pokemon_name": (
                pokemon.nickname
            ),
            "amount": status_damage,
            "hp_before": hp_before,
            "hp_after": hp_after,
            "cause": status,
            "status": status,
            "effectiveness": 1.0,
            "damage_roll": None,
            "accuracy": None,
            "base_accuracy": None,
            "effective_accuracy": None,
            "accuracy_roll": None,
            "accuracy_stage": None,
            "evasion_stage": None,
            "net_accuracy_stage": None,
            "accuracy_multiplier": None,
            "critical_roll": None,
            "critical_hit": False
        }

        if status == "BAD_POISON":

            damage_event[
                "bad_poison_counter_before"
            ] = (
                bad_poison_counter_before
            )

            damage_event[
                "bad_poison_counter_after"
            ] = (
                bad_poison_counter_after
            )

        events.append(
            damage_event
        )

        text_event = {
            "type": "POISON_TEXT",
            "side": side,
            "pokemon_index": pokemon_index,
            "pokemon_name": (
                pokemon.nickname
            ),
            "amount": status_damage,
            "hp_before": hp_before,
            "hp_after": hp_after,
            "cause": status,
            "status": status
        }

        if status == "BAD_POISON":

            text_event[
                "bad_poison_counter"
            ] = (
                bad_poison_counter_after
            )

        events.append(
            text_event
        )

        if hp_after <= 0:

            unable_to_act_sides.add(
                side
            )

            events.append(
                {
                    "type": "FAINT",
                    "side": side,
                    "pokemon_index": (
                        pokemon_index
                    ),
                    "pokemon_name": (
                        pokemon.nickname
                    ),
                    "cause": status
                }
            )

    return events

def apply_battle_status_change_event(
    event
):

    if not isinstance(
        event,
        dict
    ):

        return False

    #
    # Failed status attempts still produce STATUS_CHANGE events,
    # but they must not modify the live Pokemon.
    #

    if not event.get(
        "applied",
        False
    ):

        return False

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

        return False

    if not (
        0
        <= pokemon_index
        < len(
            team
        )
    ):

        return False

    new_status = (
        Pokemon.normalize_status(
            event.get(
                "new_status"
            )
        )
    )

    if new_status is None:

        return False

    pokemon = (
        team[
            pokemon_index
        ]
    )

    pokemon.status = (
        new_status
    )

    #
    # Sleep duration is chosen by the battle authority and carried
    # inside the status event.
    #

    if new_status == "SLEEP":

        try:

            sleep_turns = int(
                event.get(
                    "sleep_turns_after",
                    event.get(
                        "sleep_duration",
                        1
                    )
                )
            )

        except (
            TypeError,
            ValueError
        ):

            sleep_turns = 1

        pokemon.sleep_turns_remaining = max(
            1,
            min(
                3,
                sleep_turns
            )
        )

    else:

        pokemon.sleep_turns_remaining = 0

    #
    # A newly applied non-toxic status cannot retain an old toxic
    # counter.
    #
    # BAD_POISON begins with counter zero. Its first end-of-turn
    # tick advances the counter to one.
    #

    if new_status == "BAD_POISON":

        pokemon.bad_poison_counter = 0

    else:

        pokemon.bad_poison_counter = 0

    return True

def update_BATTLE_RESOLVE_TURN():

    if (
        not app.BATTLE_resolution_ready
    ):

        if (
            not is_battle_authority()
        ):

            return

        if (
            app.BATTLE_turn_resolution
            is None
        ):

            return

        resolved_turn = (
            resolve_battle_turn(
                app.BATTLE_turn_resolution
            )
        )

        if resolved_turn is None:

            app.BATTLE_player_pending_action = None
            app.BATTLE_opponent_pending_action = None

            app.BATTLE_turn_resolution = None
            app.BATTLE_turn_actions = []
            app.BATTLE_turn_events = []

            change_state(
                BATTLE_COMMAND
            )

            return

        if is_multiplayer_battle():

            remote_resolution = (
                mirror_battle_turn_resolution(
                    resolved_turn
                )
            )

            if remote_resolution is None:

                handle_multiplayer_disconnect()

                return

            sent = (
                send_packet(
                    {
                        "type": (
                            "BATTLE_TURN_RESOLUTION"
                        ),
                        "resolution": (
                            remote_resolution
                        )
                    }
                )
            )

            if not sent:

                handle_multiplayer_disconnect()

                return

        app.BATTLE_turn_resolution = (
            resolved_turn
        )

        app.BATTLE_turn_actions = (
            resolved_turn[
                "ordered_actions"
            ]
        )

        app.BATTLE_turn_events = (
            resolved_turn[
                "events"
            ]
        )

        app.BATTLE_turn_event_index = 0
        app.BATTLE_resolution_ready = True

    change_state(
        BATTLE_PRESENT_NEXT_EVENT
    )

def update_BATTLE_PRESENT_NEXT_EVENT():

    event = (
        get_current_battle_turn_event()
    )

    if event is None:

        app.BATTLE_player_pending_action = None
        app.BATTLE_opponent_pending_action = None

        app.BATTLE_turn_resolution = None
        app.BATTLE_turn_actions = []
        app.BATTLE_turn_events = []

        app.BATTLE_turn_event_index = 0
        app.BATTLE_resolution_ready = False
        app.BATTLE_current_event = None

        app.BATTLE_animation_phase = None

        app.BATTLE_player_offset_x = 0
        app.BATTLE_player_offset_y = 0

        app.BATTLE_opponent_offset_x = 0
        app.BATTLE_opponent_offset_y = 0

        app.BATTLE_flash_alpha = 0

        change_state(
            BATTLE_PRE_TURN
        )

        return

    event_type = str(
        event.get(
            "type",
            ""
        )
    ).upper()

    if event_type == "CONFUSION_SET":
        side = event.get("side")
        index = event.get("pokemon_index")
        turns = int(event.get("turns", 0))
        state = getattr(app, "BATTLE_confusion_turns", None)
        if not isinstance(state, dict):
            state = {TEXT_BATTLE_SIDE_0: {}, TEXT_BATTLE_SIDE_1: {}}
            app.BATTLE_confusion_turns = state
        side_state = state.setdefault(side, {})
        if turns > 0:
            side_state[index] = turns
        else:
            side_state.pop(index, None)
        advance_battle_turn_event()
        return

    if event_type in (
        "CONFUSION_TEXT", "CONFUSION_HURT", "CONFUSION_END",
        "CONFUSION_APPLIED", "CONFUSION_FAILED", "HEAL_FAILED"
    ):
        app.BATTLE_current_event = event
        change_state(BATTLE_RESULT_TEXT)
        return

    if event_type == "ACTION_SKIPPED":

        reason = str(
            event.get(
                "reason",
                ""
            )
        ).upper()

        if reason in (
            "PARALYSIS",
            "SLEEP",
            "FREEZE",
            "FLINCH",
            "FAKE_OUT_FAILED"
        ):

            if reason == "SLEEP":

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

                    sleep_turns_after = int(
                        event.get(
                            "sleep_turns_after",
                            0
                        )
                    )

                except (
                    TypeError,
                    ValueError
                ):

                    pokemon_index = -1
                    sleep_turns_after = 0

                if (
                    0
                    <= pokemon_index
                    < len(
                        team
                    )
                ):

                    team[
                        pokemon_index
                    ].sleep_turns_remaining = max(
                        0,
                        min(
                            3,
                            sleep_turns_after
                        )
                    )

            app.BATTLE_current_event = event

            change_state(
                BATTLE_RESULT_TEXT
            )

            return

        advance_battle_turn_event()

        return

    if event_type in (
        "WAKE_UP",
        "THAW_OUT"
    ):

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

            pokemon = (
                team[
                    pokemon_index
                ]
            )

            pokemon.status = None

            if event_type == "WAKE_UP":

                pokemon.sleep_turns_remaining = 0

        app.BATTLE_current_event = event

        change_state(
            BATTLE_RESULT_TEXT
        )

        return

    if event_type == "MOVE_TEXT":

        side = (
            event.get(
                "side"
            )
        )

        if side == TEXT_BATTLE_SIDE_1:

            reveal_battle_opponent_move(
                event.get(
                    "pokemon_index"
                ),
                event.get(
                    "move_index"
                )
            )

        change_state(
            BATTLE_MOVE_TEXT
        )

        return

    if event_type == "MOVE_ANIMATION":

        app.BATTLE_current_event = event

        app.BATTLE_event_start_time = 0
        app.BATTLE_animation_phase = None

        app.BATTLE_player_offset_x = 0
        app.BATTLE_player_offset_y = 0

        app.BATTLE_opponent_offset_x = 0
        app.BATTLE_opponent_offset_y = 0

        app.BATTLE_flash_alpha = 0

        change_state(
            BATTLE_MOVE_ANIMATION
        )

        return

    if event_type == "HEAL":
        app.BATTLE_current_event = event
        change_state(BATTLE_DAMAGE)
        return

    if event_type == "HEAL_TEXT":
        app.BATTLE_current_event = event
        change_state(BATTLE_RESULT_TEXT)
        return

    if event_type == "DAMAGE":

        app.BATTLE_current_event = event

        change_state(
            BATTLE_DAMAGE
        )

        return

    if event_type in (
        "STAT_STAGE_CHANGE",
        "CRITICAL_STAGE_CHANGE"
    ):

        app.BATTLE_current_event = event


        change_state(
            BATTLE_STAT_CHANGE_TEXT
        )


        return

    if event_type == "STATUS_CHANGE":

        apply_battle_status_change_event(
            event
        )

        app.BATTLE_current_event = event

        change_state(
            BATTLE_RESULT_TEXT
        )

        return

    if event_type == "POISON_TEXT":

        app.BATTLE_current_event = event

        change_state(
            BATTLE_RESULT_TEXT
        )

        return

    if event_type == "SWITCH":

        side = (
            event.get(
                "side"
            )
        )

        if event.get("forced", False):
            app.BATTLE_fake_out_eligible[side] = True
        if side == TEXT_BATTLE_SIDE_1:

            reveal_battle_opponent_pokemon(
                event.get(
                    "to_index"
                )
            )

        app.BATTLE_current_event = event
        app.BATTLE_event_start_time = 0

        change_state(
            BATTLE_SWITCH
        )

        return

    if event_type == "FAINT":

        app.BATTLE_current_event = event

        change_state(
            BATTLE_FAINT
        )

        return

    if event_type in (
        "MISS",
        "CRITICAL_HIT",
        "EFFECTIVENESS"
    ):

        app.BATTLE_current_event = event

        change_state(
            BATTLE_RESULT_TEXT
        )

        return

    if event_type == "TURN_COMPLETE":
        # Apply identically on host and joiner using mirrored local events.
        switched_sides = {
            item.get("side")
            for item in (app.BATTLE_turn_events or [])
            if isinstance(item, dict)
            and item.get("type") == "SWITCH"
        }
        app.BATTLE_fake_out_eligible = {
            TEXT_BATTLE_SIDE_0: TEXT_BATTLE_SIDE_0 in switched_sides,
            TEXT_BATTLE_SIDE_1: TEXT_BATTLE_SIDE_1 in switched_sides
        }
        resolution = (
            app.BATTLE_turn_resolution
        )

        battle_result = None

        if isinstance(
            resolution,
            dict
        ):

            battle_result = (
                resolution.get(
                    "battle_result"
                )
            )

        if battle_result is not None:

            change_state(
                BATTLE_OUTCOME_TEXT
            )

            return

        advance_battle_turn_event()

        return

    advance_battle_turn_event()

def build_simulated_battle_statuses(
    side_0_team,
    side_1_team
):

    return {
        TEXT_BATTLE_SIDE_0: [
            Pokemon.normalize_status(
                pokemon.status
            )
            for pokemon
            in side_0_team
        ],
        TEXT_BATTLE_SIDE_1: [
            Pokemon.normalize_status(
                pokemon.status
            )
            for pokemon
            in side_1_team
        ]
    }

def resolve_battle_status_effect(
    target_side,
    target_index,
    move_index,
    move,
    effect,
    simulated_statuses
):

    if (
        target_side
        not in simulated_statuses
    ):

        return None

    side_statuses = (
        simulated_statuses[
            target_side
        ]
    )

    if not (
        0
        <= target_index
        < len(
            side_statuses
        )
    ):

        return None

    requested_status = (
        Pokemon.normalize_status(
            effect.get(
                "status"
            )
        )
    )

    if requested_status is None:

        return None

    old_status = (
        Pokemon.normalize_status(
            side_statuses[
                target_index
            ]
        )
    )

    #
    # A Pokemon can have only one major status condition.
    #

    if old_status is not None:

        return {
            "type": "STATUS_CHANGE",
            "side": target_side,
            "pokemon_index": target_index,
            "move_index": move_index,
            "move_name": move.name,
            "old_status": old_status,
            "new_status": old_status,
            "requested_status": requested_status,
            "applied": False,
            "reason": "ALREADY_STATUS",
            "immunity_reason": None,
            "effect_chance": effect.get(
                "chance",
                100
            ),
            "effect_roll": effect.get(
                "_resolved_roll"
            ),
            "roll_group": effect.get(
                "roll_group",
                "PRIMARY"
            )
        }

    target_team = (
        get_battle_side_team(
            target_side
        )
    )

    if not (
        0
        <= target_index
        < len(
            target_team
        )
    ):

        return None

    target_pokemon = (
        target_team[
            target_index
        ]
    )

    try:

        target_types = [
            str(
                type_name
            ).strip().upper()
            for type_name
            in target_pokemon.species.types
        ]

    except (
        AttributeError,
        TypeError
    ):

        target_types = []

    #
    # Grass-type Pokemon are immune to powder and spore moves.
    #

    is_powder_move = bool(
        effect.get(
            "powder_move",
            False
        )
    )

    if (
        is_powder_move
        and
        "GRASS"
        in target_types
    ):

        return {
            "type": "STATUS_CHANGE",
            "side": target_side,
            "pokemon_index": target_index,
            "move_index": move_index,
            "move_name": move.name,
            "old_status": old_status,
            "new_status": old_status,
            "requested_status": requested_status,
            "applied": False,
            "reason": "IMMUNE",
            "immunity_reason": "POWDER",
            "effect_chance": effect.get(
                "chance",
                100
            ),
            "effect_roll": effect.get(
                "_resolved_roll"
            ),
            "roll_group": effect.get(
                "roll_group",
                "PRIMARY"
            )
        }

    #
    # Apply restrictions defined by the individual effect.
    #

    blocked_target_types = (
        effect.get(
            "blocked_target_types",
            []
        )
    )

    if not isinstance(
        blocked_target_types,
        (
            list,
            tuple,
            set
        )
    ):

        blocked_target_types = []

    normalized_blocked_types = {
        str(
            type_name
        ).strip().upper()
        for type_name
        in blocked_target_types
        if str(
            type_name
        ).strip()
        != ""
    }

    blocking_types = [
        type_name
        for type_name
        in target_types
        if type_name
        in normalized_blocked_types
    ]

    if len(
        blocking_types
    ) > 0:

        return {
            "type": "STATUS_CHANGE",
            "side": target_side,
            "pokemon_index": target_index,
            "move_index": move_index,
            "move_name": move.name,
            "old_status": old_status,
            "new_status": old_status,
            "requested_status": requested_status,
            "applied": False,
            "reason": "IMMUNE",
            "immunity_reason": (
                "BLOCKED_TARGET_TYPE"
            ),
            "blocked_target_type": (
                blocking_types[
                    0
                ]
            ),
            "effect_chance": effect.get(
                "chance",
                100
            ),
            "effect_roll": effect.get(
                "_resolved_roll"
            ),
            "roll_group": effect.get(
                "roll_group",
                "PRIMARY"
            )
        }

    #
    # Electric-type Pokemon cannot receive paralysis.
    #

    if (
        requested_status
        == "PARALYSIS"
        and
        "ELECTRIC"
        in target_types
    ):

        return {
            "type": "STATUS_CHANGE",
            "side": target_side,
            "pokemon_index": target_index,
            "move_index": move_index,
            "move_name": move.name,
            "old_status": old_status,
            "new_status": old_status,
            "requested_status": requested_status,
            "applied": False,
            "reason": "IMMUNE",
            "immunity_reason": "ELECTRIC_TYPE",
            "effect_chance": effect.get(
                "chance",
                100
            ),
            "effect_roll": effect.get(
                "_resolved_roll"
            ),
            "roll_group": effect.get(
                "roll_group",
                "PRIMARY"
            )
        }

    #
    # Fire-type Pokemon cannot receive burn.
    #

    if (
        requested_status
        == "BURN"
        and
        "FIRE"
        in target_types
    ):

        return {
            "type": "STATUS_CHANGE",
            "side": target_side,
            "pokemon_index": target_index,
            "move_index": move_index,
            "move_name": move.name,
            "old_status": old_status,
            "new_status": old_status,
            "requested_status": requested_status,
            "applied": False,
            "reason": "IMMUNE",
            "immunity_reason": "FIRE_TYPE",
            "effect_chance": effect.get(
                "chance",
                100
            ),
            "effect_roll": effect.get(
                "_resolved_roll"
            ),
            "roll_group": effect.get(
                "roll_group",
                "PRIMARY"
            )
        }

    #
    # Ice-type Pokemon cannot receive freeze.
    #

    if (
        requested_status
        == "FREEZE"
        and
        "ICE"
        in target_types
    ):

        return {
            "type": "STATUS_CHANGE",
            "side": target_side,
            "pokemon_index": target_index,
            "move_index": move_index,
            "move_name": move.name,
            "old_status": old_status,
            "new_status": old_status,
            "requested_status": requested_status,
            "applied": False,
            "reason": "IMMUNE",
            "immunity_reason": "ICE_TYPE",
            "effect_chance": effect.get(
                "chance",
                100
            ),
            "effect_roll": effect.get(
                "_resolved_roll"
            ),
            "roll_group": effect.get(
                "roll_group",
                "PRIMARY"
            )
        }

    #
    # Poison- and Steel-type Pokemon cannot receive normal poison
    # or bad poison.
    #

    if (
        requested_status
        in (
            "POISON",
            "BAD_POISON"
        )
        and
        (
            "POISON"
            in target_types
            or
            "STEEL"
            in target_types
        )
    ):

        if "POISON" in target_types:

            immunity_reason = (
                "POISON_TYPE"
            )

        else:

            immunity_reason = (
                "STEEL_TYPE"
            )

        return {
            "type": "STATUS_CHANGE",
            "side": target_side,
            "pokemon_index": target_index,
            "move_index": move_index,
            "move_name": move.name,
            "old_status": old_status,
            "new_status": old_status,
            "requested_status": requested_status,
            "applied": False,
            "reason": "IMMUNE",
            "immunity_reason": immunity_reason,
            "effect_chance": effect.get(
                "chance",
                100
            ),
            "effect_roll": effect.get(
                "_resolved_roll"
            ),
            "roll_group": effect.get(
                "roll_group",
                "PRIMARY"
            )
        }

    #
    # The target is eligible. Update the simulated status so later
    # actions in this resolved turn can see it.
    #

    side_statuses[
        target_index
    ] = requested_status

    status_event = {
        "type": "STATUS_CHANGE",
        "side": target_side,
        "pokemon_index": target_index,
        "move_index": move_index,
        "move_name": move.name,
        "old_status": old_status,
        "new_status": requested_status,
        "requested_status": requested_status,
        "applied": True,
        "reason": None,
        "immunity_reason": None,
        "effect_chance": effect.get(
            "chance",
            100
        ),
        "effect_roll": effect.get(
            "_resolved_roll"
        ),
        "roll_group": effect.get(
            "roll_group",
            "PRIMARY"
        )
    }

    #
    # The authority chooses the sleep duration exactly once.
    #
    # Both multiplayer clients receive and apply this same value
    # through the resolved STATUS_CHANGE event.
    #

    if requested_status == "SLEEP":

        sleep_turns = (
            random.randint(
                1,
                3
            )
        )

        status_event[
            "sleep_turns_before"
        ] = 0

        status_event[
            "sleep_turns_after"
        ] = sleep_turns

        status_event[
            "sleep_duration"
        ] = sleep_turns

    return status_event

def resolve_battle_move_status_effects(
    side,
    opposing_side,
    attacker_index,
    defender_index,
    move_index,
    move,
    simulated_statuses,
    allow_opponent_effects=True
):

    move_effects = getattr(
        move,
        "effects",
        []
    )

    if not isinstance(
        move_effects,
        list
    ):

        return []

    effect_groups = {}

    for effect in move_effects:

        if not isinstance(
            effect,
            dict
        ):

            continue

        if (
            effect.get(
                "effect"
            )
            != "STATUS"
        ):

            continue

        roll_group = str(
            effect.get(
                "roll_group",
                "PRIMARY"
            )
        ).strip().upper()

        if roll_group == "":

            roll_group = "PRIMARY"

        if roll_group not in effect_groups:

            effect_groups[
                roll_group
            ] = []

        effect_groups[
            roll_group
        ].append(
            effect
        )

    resolved_events = []

    for (
        roll_group,
        grouped_effects
    ) in effect_groups.items():

        if len(
            grouped_effects
        ) == 0:

            continue

        first_effect = (
            grouped_effects[
                0
            ]
        )

        try:

            effect_chance = int(
                first_effect.get(
                    "chance",
                    100
                )
            )

        except (
            TypeError,
            ValueError
        ):

            effect_chance = 100

        effect_chance = max(
            0,
            min(
                100,
                effect_chance
            )
        )

        if effect_chance >= 100:

            effect_roll = None
            effect_succeeded = True

        elif effect_chance <= 0:

            effect_roll = None
            effect_succeeded = False

        else:

            effect_roll = (
                random.randint(
                    1,
                    100
                )
            )

            effect_succeeded = (
                effect_roll
                <= effect_chance
            )

        if not effect_succeeded:

            continue

        for effect in grouped_effects:

            effect_target = str(
                effect.get(
                    "target",
                    ""
                )
            ).upper()

            if effect_target == "SELF":

                target_side = (
                    side
                )

                target_index = (
                    attacker_index
                )

            elif effect_target == "OPPONENT":

                if not allow_opponent_effects:

                    continue

                target_side = (
                    opposing_side
                )

                target_index = (
                    defender_index
                )

            else:

                continue

            resolved_effect = (
                effect.copy()
            )

            resolved_effect[
                "_resolved_roll"
            ] = (
                effect_roll
            )

            resolved_effect[
                "roll_group"
            ] = (
                roll_group
            )

            status_event = (
                resolve_battle_status_effect(
                    target_side=target_side,
                    target_index=target_index,
                    move_index=move_index,
                    move=move,
                    effect=resolved_effect,
                    simulated_statuses=(
                        simulated_statuses
                    )
                )
            )

            if status_event is not None:

                resolved_events.append(
                    status_event
                )

    return resolved_events

def update_BATTLE_OUTCOME_TEXT():

    update_battle_text()

def update_BATTLE_RESULT_TEXT():

    update_battle_text()


def update_BATTLE_MOVE_TEXT():

    update_battle_text()



def get_battle_accuracy_stage_multiplier(
    net_stage
):

    net_stage = (
        Pokemon.normalize_modifier(
            net_stage
        )
    )

    if net_stage >= 0:

        return (
            (
                3
                + net_stage
            )
            / 3
        )

    return (
        3
        / (
            3
            + abs(
                net_stage
            )
        )
    )

def update_BATTLE_DETAILS():

    return

def update_BATTLE_SWITCH():

    update_battle_text()

    side = (
        app.BATTLE_switch_side
    )

    phase = (
        app.BATTLE_switch_phase
    )

    if (
        side
        not in (
            TEXT_BATTLE_SIDE_0,
            TEXT_BATTLE_SIDE_1
        )
    ):

        advance_battle_turn_event()

        return

    if phase == "READY":

        return

    current_time = (
        pygame.time.get_ticks()
    )

    elapsed_time = (
        current_time
        - app.BATTLE_switch_phase_start_time
    )

    if phase == "PLAYER_OUT":

        progress = min(
            1.0,
            elapsed_time
            / NUM_BATTLE_SWITCH_OUT_DURATION
        )

        app.BATTLE_player_offset_y = int(
            64
            * progress
        )

        if progress < 1.0:

            return

        team = (
            get_battle_side_team(
                side
            )
        )

        to_index = (
            app.BATTLE_switch_to_index
        )

        if not (
            0
            <= to_index
            < len(
                team
            )
        ):

            advance_battle_turn_event()

            return

        incoming_pokemon = (
            team[
                to_index
            ]
        )

        #
        # The outgoing Pokemon loses all temporary stat stages
        # when it leaves battle.
        #
        # This must happen before player_lead changes, because
        # get_battle_side_active_pokemon() still needs to return
        # the outgoing Pokemon.
        #

        reset_battle_side_active_stat_modifiers(
            side
        )

        app.player_lead = (
            to_index
        )


        app.BATTLE_displayed_player_hp = (
            incoming_pokemon.hp_current
        )

        app.BATTLE_player_offset_y = 64

        app.BATTLE_switch_phase = (
            "PLAYER_IN"
        )

        app.BATTLE_switch_phase_start_time = (
            current_time
        )

        return

    if phase == "PLAYER_IN":

        progress = min(
            1.0,
            elapsed_time
            / NUM_BATTLE_SWITCH_IN_DURATION
        )

        app.BATTLE_player_offset_y = int(
            64
            * (
                1.0
                - progress
            )
        )

        if progress < 1.0:

            return

        app.BATTLE_player_offset_y = 0

        app.BATTLE_switch_phase = (
            "READY"
        )

        return

    if phase == "OPPONENT_RECALL_OPEN":

        progress = min(
            1.0,
            elapsed_time
            / NUM_BATTLE_SWITCH_OPPONENT_RECALL_OPEN_DURATION
        )

        if progress < 0.5:

            app.BATTLE_switch_opponent_ball_row = (
                NUM_POKEBALL_PARTIAL_ROW
            )

        else:

            app.BATTLE_switch_opponent_ball_row = (
                NUM_POKEBALL_OPEN_ROW
            )

        if progress < 1.0:

            return

        app.BATTLE_switch_phase = (
            "OPPONENT_RECALL"
        )

        app.BATTLE_switch_phase_start_time = (
            current_time
        )

        return

    if phase == "OPPONENT_RECALL":

        progress = min(
            1.0,
            elapsed_time
            / NUM_BATTLE_SWITCH_OPPONENT_RECALL_DURATION
        )

        app.BATTLE_switch_opponent_pokemon_alpha = int(
            255
            * (
                1.0
                - progress
            )
        )

        app.BATTLE_switch_opponent_pokemon_scale = max(
            0.05,
            1.0
            - progress
        )

        if progress < 1.0:

            return

        app.BATTLE_switch_opponent_pokemon_alpha = 0
        app.BATTLE_switch_opponent_pokemon_scale = 0.05

        app.BATTLE_switch_opponent_ball_visible = False

        team = (
            get_battle_side_team(
                side
            )
        )

        to_index = (
            app.BATTLE_switch_to_index
        )

        if not (
            0
            <= to_index
            < len(
                team
            )
        ):

            advance_battle_turn_event()

            return

        incoming_pokemon = (
            team[
                to_index
            ]
        )

        #
        # The outgoing Pokemon loses all temporary stat stages
        # when it leaves battle.
        #
        # This must happen before opponent_lead changes.
        #

        reset_battle_side_active_stat_modifiers(
            side
        )

        app.opponent_lead = (
            to_index
        )

        app.BATTLE_displayed_opponent_hp = (
            incoming_pokemon.hp_current
        )

        app.BATTLE_switch_opponent_ball_row = (
            NUM_POKEBALL_CLOSED_ROW
        )

        app.BATTLE_switch_opponent_ball_y = (
            Y_BATTLE_SWITCH_OPPONENT_NEW_BALL_START
        )

        app.BATTLE_switch_opponent_pokemon_alpha = 0
        app.BATTLE_switch_opponent_pokemon_scale = 0.05

        app.BATTLE_switch_opponent_ball_visible = True

        app.BATTLE_switch_phase = (
            "OPPONENT_BALL_DROP"
        )

        app.BATTLE_switch_phase_start_time = (
            current_time
        )

        return

    if phase == "OPPONENT_BALL_DROP":

        progress = min(
            1.0,
            elapsed_time
            / NUM_BATTLE_SWITCH_OPPONENT_BALL_DROP_DURATION
        )

        app.BATTLE_switch_opponent_ball_y = (
            Y_BATTLE_SWITCH_OPPONENT_NEW_BALL_START
            +
            (
                Y_BATTLE_SWITCH_OPPONENT_NEW_BALL_END
                - Y_BATTLE_SWITCH_OPPONENT_NEW_BALL_START
            )
            * progress
        )

        if progress < 1.0:

            return

        app.BATTLE_switch_opponent_ball_y = (
            Y_BATTLE_SWITCH_OPPONENT_NEW_BALL_END
        )

        app.BATTLE_switch_phase = (
            "OPPONENT_REVEAL"
        )

        app.BATTLE_switch_phase_start_time = (
            current_time
        )

        return

    if phase == "OPPONENT_REVEAL":

        progress = min(
            1.0,
            elapsed_time
            / NUM_BATTLE_SWITCH_OPPONENT_REVEAL_DURATION
        )

        if progress < 0.25:

            app.BATTLE_switch_opponent_ball_row = (
                NUM_POKEBALL_PARTIAL_ROW
            )

        else:

            app.BATTLE_switch_opponent_ball_row = (
                NUM_POKEBALL_OPEN_ROW
            )

        app.BATTLE_switch_opponent_pokemon_alpha = int(
            255
            * progress
        )

        app.BATTLE_switch_opponent_pokemon_scale = max(
            0.05,
            progress
        )

        if progress < 1.0:

            return

        app.BATTLE_switch_opponent_pokemon_alpha = 255
        app.BATTLE_switch_opponent_pokemon_scale = 1.0

        app.BATTLE_switch_opponent_ball_visible = False

        app.BATTLE_switch_phase = (
            "READY"
        )

        return

    advance_battle_turn_event()

def get_pokemon_stat_modifier_snapshot(
    pokemon
):


    if pokemon is None:


        return {
            "ATK": 0,
            "DEF": 0,
            "SPA": 0,
            "SPD": 0,
            "SPE": 0,
            "ACC": 0,
            "EVA": 0,
            "CRIT": 0
        }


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


    critical_stage = max(
        0,
        min(
            2,
            critical_stage
        )
    )


    return {
        "ATK": (
            pokemon.get_stat_modifier(
                "ATK"
            )
        ),
        "DEF": (
            pokemon.get_stat_modifier(
                "DEF"
            )
        ),
        "SPA": (
            pokemon.get_stat_modifier(
                "SPA"
            )
        ),
        "SPD": (
            pokemon.get_stat_modifier(
                "SPD"
            )
        ),
        "SPE": (
            pokemon.get_stat_modifier(
                "SPE"
            )
        ),
        "ACC": (
            pokemon.get_stat_modifier(
                "ACC"
            )
        ),
        "EVA": (
            pokemon.get_stat_modifier(
                "EVA"
            )
        ),
        "CRIT": critical_stage
    }

def build_simulated_battle_stat_modifiers(
    side_0_team,
    side_1_team
):

    return {
        TEXT_BATTLE_SIDE_0: [
            get_pokemon_stat_modifier_snapshot(
                pokemon
            )
            for pokemon in side_0_team
        ],
        TEXT_BATTLE_SIDE_1: [
            get_pokemon_stat_modifier_snapshot(
                pokemon
            )
            for pokemon in side_1_team
        ]
    }

def reset_simulated_stat_modifiers(
    simulated_stat_modifiers,
    side,
    pokemon_index
):


    side_modifiers = (
        simulated_stat_modifiers.get(
            side
        )
    )


    if not isinstance(
        side_modifiers,
        list
    ):


        return


    if not (
        0
        <= pokemon_index
        < len(
            side_modifiers
        )
    ):


        return


    side_modifiers[
        pokemon_index
    ] = {
        "ATK": 0,
        "DEF": 0,
        "SPA": 0,
        "SPD": 0,
        "SPE": 0,
        "ACC": 0,
        "EVA": 0,
        "CRIT": 0
    }

def build_simulated_battle_pokemon(
    pokemon,
    simulated_modifiers
):


    simulated_pokemon = (
        copy.copy(
            pokemon
        )
    )


    if not isinstance(
        simulated_modifiers,
        dict
    ):


        simulated_modifiers = {}


    simulated_pokemon.attack_modifier = (
        Pokemon.normalize_modifier(
            simulated_modifiers.get(
                "ATK",
                0
            )
        )
    )


    simulated_pokemon.defense_modifier = (
        Pokemon.normalize_modifier(
            simulated_modifiers.get(
                "DEF",
                0
            )
        )
    )


    simulated_pokemon.special_attack_modifier = (
        Pokemon.normalize_modifier(
            simulated_modifiers.get(
                "SPA",
                0
            )
        )
    )


    simulated_pokemon.special_defense_modifier = (
        Pokemon.normalize_modifier(
            simulated_modifiers.get(
                "SPD",
                0
            )
        )
    )


    simulated_pokemon.speed_modifier = (
        Pokemon.normalize_modifier(
            simulated_modifiers.get(
                "SPE",
                0
            )
        )
    )


    simulated_pokemon.accuracy_modifier = (
        Pokemon.normalize_modifier(
            simulated_modifiers.get(
                "ACC",
                0
            )
        )
    )


    simulated_pokemon.evasion_modifier = (
        Pokemon.normalize_modifier(
            simulated_modifiers.get(
                "EVA",
                0
            )
        )
    )


    #
    # Temporary critical-hit stage bonus.
    #
    # This is separate from ordinary stat stages.
    #


    try:


        critical_stage = int(
            simulated_modifiers.get(
                "CRIT",
                0
            )
        )


    except (
        TypeError,
        ValueError
    ):


        critical_stage = 0


    simulated_pokemon.critical_stage_modifier = max(
        0,
        min(
            2,
            critical_stage
        )
    )


    return simulated_pokemon

def resolve_battle_stat_stage_effect(
    target_side,
    target_index,
    move_index,
    move,
    effect,
    simulated_stat_modifiers
):

    if not isinstance(
        effect,
        dict
    ):

        return None

    if (
        effect.get(
            "effect"
        )
        != "STAT_STAGE"
    ):

        return None

    stat_name = str(
        effect.get(
            "stat",
            ""
        )
    ).upper()

    valid_stat_names = (
        "ATK",
        "DEF",
        "SPA",
        "SPD",
        "SPE",
        "ACC",
        "EVA"
    )

    if (
        stat_name
        not in valid_stat_names
    ):

        return None

    try:

        requested_stages = int(
            effect.get(
                "stages",
                0
            )
        )

    except (
        TypeError,
        ValueError
    ):

        requested_stages = 0

    if requested_stages == 0:

        return None

    try:

        chance = int(
            effect.get(
                "chance",
                100
            )
        )

    except (
        TypeError,
        ValueError
    ):

        chance = 100

    chance = max(
        0,
        min(
            100,
            chance
        )
    )

    side_modifiers = (
        simulated_stat_modifiers.get(
            target_side
        )
    )

    if not isinstance(
        side_modifiers,
        list
    ):

        return None

    if not (
        0
        <= target_index
        < len(
            side_modifiers
        )
    ):

        return None

    pokemon_modifiers = (
        side_modifiers[
            target_index
        ]
    )

    if not isinstance(
        pokemon_modifiers,
        dict
    ):

        return None

    try:

        old_stage = int(
            pokemon_modifiers.get(
                stat_name,
                0
            )
        )

    except (
        TypeError,
        ValueError
    ):

        old_stage = 0

    old_stage = max(
        -6,
        min(
            6,
            old_stage
        )
    )

    new_stage = max(
        -6,
        min(
            6,
            old_stage
            + requested_stages
        )
    )

    applied_stages = (
        new_stage
        - old_stage
    )

    pokemon_modifiers[
        stat_name
    ] = (
        new_stage
    )

    return {
        "type": "STAT_STAGE_CHANGE",
        "side": target_side,
        "pokemon_index": target_index,
        "move_index": move_index,
        "move_name": move.name,
        "stat": stat_name,
        "old_stage": old_stage,
        "requested_stages": (
            requested_stages
        ),
        "applied_stages": (
            applied_stages
        ),
        "new_stage": new_stage,
        "effect_chance": chance,
        "effect_roll": (
            effect.get(
                "_resolved_roll"
            )
        ),
        "effect_roll_group": (
            effect.get(
                "roll_group",
                "PRIMARY"
            )
        )
    }

def resolve_battle_move_stat_effects(
    side,
    opposing_side,
    attacker_index,
    defender_index,
    move_index,
    move,
    simulated_stat_modifiers,
    allow_opponent_effects=True
):

    move_effects = getattr(
        move,
        "effects",
        []
    )

    if not isinstance(
        move_effects,
        list
    ):

        return []

    #
    # Effects sharing a roll_group use one authoritative roll.
    #
    # This is important for bundled effects such as Ancient Power:
    #
    # - one 10% roll;
    # - if successful, all five stat boosts apply.
    #

    effect_groups = {}

    for effect in move_effects:

        if not isinstance(
            effect,
            dict
        ):

            continue

        if (
            effect.get(
                "effect"
            )
            != "STAT_STAGE"
        ):

            continue

        roll_group = str(
            effect.get(
                "roll_group",
                "PRIMARY"
            )
        ).strip().upper()

        if roll_group == "":

            roll_group = (
                "PRIMARY"
            )

        if (
            roll_group
            not in effect_groups
        ):

            effect_groups[
                roll_group
            ] = []

        effect_groups[
            roll_group
        ].append(
            effect
        )

    resolved_events = []

    for (
        roll_group,
        grouped_effects
    ) in effect_groups.items():

        if len(
            grouped_effects
        ) == 0:

            continue

        first_effect = (
            grouped_effects[
                0
            ]
        )

        try:

            effect_chance = int(
                first_effect.get(
                    "chance",
                    100
                )
            )

        except (
            TypeError,
            ValueError
        ):

            effect_chance = 100

        effect_chance = max(
            0,
            min(
                100,
                effect_chance
            )
        )

        #
        # A deterministic effect does not consume a random roll.
        #

        if effect_chance >= 100:

            effect_roll = None
            effect_succeeded = True

        elif effect_chance <= 0:

            effect_roll = None
            effect_succeeded = False

        else:

            effect_roll = (
                random.randint(
                    1,
                    100
                )
            )

            effect_succeeded = (
                effect_roll
                <= effect_chance
            )

        if not effect_succeeded:

            continue

        for effect in grouped_effects:

            effect_target = str(
                effect.get(
                    "target",
                    ""
                )
            ).upper()

            if effect_target == "SELF":

                target_side = (
                    side
                )

                target_index = (
                    attacker_index
                )

            elif effect_target == "OPPONENT":

                #
                # Do not apply a target stat drop after that target
                # has already fainted from the damaging move.
                #
                # Self-effects still apply after a knockout.
                #

                if not allow_opponent_effects:

                    continue

                target_side = (
                    opposing_side
                )

                target_index = (
                    defender_index
                )

            else:

                continue

            resolved_effect = (
                effect.copy()
            )

            resolved_effect[
                "_resolved_roll"
            ] = (
                effect_roll
            )

            resolved_effect[
                "roll_group"
            ] = (
                roll_group
            )

            stage_event = (
                resolve_battle_stat_stage_effect(
                    target_side=(
                        target_side
                    ),
                    target_index=(
                        target_index
                    ),
                    move_index=(
                        move_index
                    ),
                    move=move,
                    effect=(
                        resolved_effect
                    ),
                    simulated_stat_modifiers=(
                        simulated_stat_modifiers
                    )
                )
            )

            if stage_event is not None:

                resolved_events.append(
                    stage_event
                )

    return resolved_events

def update_BATTLE_MOVE_ANIMATION():

    event = (
        app.BATTLE_current_event
    )

    if not isinstance(
        event,
        dict
    ):

        advance_battle_turn_event()

        return

    current_time = (
        pygame.time.get_ticks()
    )

    animation_name = (
        event.get(
            "animation"
        )
    )

    if (
        app.BATTLE_event_start_time
        == 0
    ):

        app.BATTLE_event_start_time = (
            current_time
        )

        if (
            animation_name
            == "PHYSICAL_LUNGE"
        ):

            app.BATTLE_animation_phase = (
                "LUNGE"
            )

        elif (
            animation_name
            == "SPECIAL_FLASH"
        ):

            app.BATTLE_animation_phase = (
                "FLASH"
            )

            move_type = (
                event.get(
                    "move_type",
                    "Normal"
                )
            )

            app.BATTLE_flash_color = (
                TYPE_COLORS.get(
                    move_type,
                    COLOR_WHITE
                )
            )

            app.BATTLE_flash_alpha = 180

        elif (
            animation_name
            in (
                "BUFF",
                "DEBUFF"
            )
        ):

            app.BATTLE_animation_phase = (
                animation_name
            )

            app.BATTLE_flash_alpha = 0

        else:

            advance_battle_turn_event()

        return

    elapsed_time = (
        current_time
        - app.BATTLE_event_start_time
    )

    if (
        animation_name
        == "PHYSICAL_LUNGE"
    ):

        side = (
            event.get(
                "side"
            )
        )

        if (
            app.BATTLE_animation_phase
            == "LUNGE"
        ):

            progress = min(
                1.0,
                elapsed_time
                / NUM_BATTLE_PHYSICAL_LUNGE_DURATION
            )

            if (
                side
                == TEXT_BATTLE_SIDE_0
            ):

                app.BATTLE_player_offset_x = int(
                    96
                    * progress
                )

                app.BATTLE_player_offset_y = int(
                    -48
                    * progress
                )

            elif (
                side
                == TEXT_BATTLE_SIDE_1
            ):

                app.BATTLE_opponent_offset_x = int(
                    -96
                    * progress
                )

                app.BATTLE_opponent_offset_y = int(
                    48
                    * progress
                )

            if progress < 1.0:

                return

            app.BATTLE_animation_phase = (
                "RETURN"
            )

            app.BATTLE_event_start_time = (
                current_time
            )

            return

        if (
            app.BATTLE_animation_phase
            == "RETURN"
        ):

            progress = min(
                1.0,
                elapsed_time
                / NUM_BATTLE_PHYSICAL_RETURN_DURATION
            )

            if (
                side
                == TEXT_BATTLE_SIDE_0
            ):

                app.BATTLE_player_offset_x = int(
                    96
                    * (
                        1.0
                        - progress
                    )
                )

                app.BATTLE_player_offset_y = int(
                    -48
                    * (
                        1.0
                        - progress
                    )
                )

            elif (
                side
                == TEXT_BATTLE_SIDE_1
            ):

                app.BATTLE_opponent_offset_x = int(
                    -96
                    * (
                        1.0
                        - progress
                    )
                )

                app.BATTLE_opponent_offset_y = int(
                    48
                    * (
                        1.0
                        - progress
                    )
                )

            if progress < 1.0:

                return

            app.BATTLE_player_offset_x = 0
            app.BATTLE_player_offset_y = 0

            app.BATTLE_opponent_offset_x = 0
            app.BATTLE_opponent_offset_y = 0

            app.BATTLE_animation_phase = None
            app.BATTLE_event_start_time = 0

            advance_battle_turn_event()

            return

        app.BATTLE_player_offset_x = 0
        app.BATTLE_player_offset_y = 0

        app.BATTLE_opponent_offset_x = 0
        app.BATTLE_opponent_offset_y = 0

        app.BATTLE_animation_phase = None
        app.BATTLE_event_start_time = 0

        advance_battle_turn_event()

        return

    if (
        animation_name
        == "SPECIAL_FLASH"
    ):

        progress = min(
            1.0,
            elapsed_time
            / NUM_BATTLE_SPECIAL_FLASH_DURATION
        )

        app.BATTLE_flash_alpha = int(
            180
            * (
                1.0
                - progress
            )
        )

        if progress < 1.0:

            return

        app.BATTLE_flash_alpha = 0
        app.BATTLE_animation_phase = None
        app.BATTLE_event_start_time = 0

        advance_battle_turn_event()

        return

    if (
        animation_name
        in (
            "BUFF",
            "DEBUFF"
        )
    ):

        total_duration = (
            NUM_BATTLE_BUFF_RISE_DURATION
            + NUM_BATTLE_BUFF_RETURN_DURATION
        )

        if elapsed_time < total_duration:

            return

        app.BATTLE_player_offset_x = 0
        app.BATTLE_player_offset_y = 0

        app.BATTLE_opponent_offset_x = 0
        app.BATTLE_opponent_offset_y = 0

        app.BATTLE_flash_alpha = 0
        app.BATTLE_animation_phase = None
        app.BATTLE_event_start_time = 0

        advance_battle_turn_event()

        return

    app.BATTLE_animation_phase = None
    app.BATTLE_event_start_time = 0

    advance_battle_turn_event()

def get_battle_accuracy_stage_multiplier(
    net_stage
):

    try:

        net_stage = int(
            net_stage
        )

    except (
        TypeError,
        ValueError
    ):

        net_stage = 0

    net_stage = max(
        -6,
        min(
            6,
            net_stage
        )
    )

    if net_stage >= 0:

        return (
            (
                3
                + net_stage
            )
            / 3
        )

    return (
        3
        / (
            3
            + abs(
                net_stage
            )
        )
    )

def update_BATTLE_DAMAGE():

    event = (
        app.BATTLE_current_event
    )

    if not isinstance(
        event,
        dict
    ):

        advance_battle_turn_event()

        return

    target_side = (
        app.BATTLE_damage_target_side
    )

    if (
        target_side
        not in (
            TEXT_BATTLE_SIDE_0,
            TEXT_BATTLE_SIDE_1
        )
    ):

        advance_battle_turn_event()

        return

    current_time = (
        pygame.time.get_ticks()
    )

    elapsed_time = (
        current_time
        - app.BATTLE_event_start_time
    )

    blink_index = (
        elapsed_time
        // NUM_BATTLE_DAMAGE_BLINK_INTERVAL
    )

    app.BATTLE_damage_blink_visible = (
        event.get("type") == "HEAL"
        or blink_index % 2 == 0
    )

    drain_progress = min(
        1.0,
        elapsed_time
        / NUM_BATTLE_DAMAGE_DRAIN_DURATION
    )

    hp_before = (
        app.BATTLE_damage_hp_before
    )

    hp_after = (
        app.BATTLE_damage_hp_after
    )

    displayed_hp = round(
        hp_before
        +
        (
            hp_after
            - hp_before
        )
        * drain_progress
    )

    displayed_hp = max(
        min(hp_before, hp_after),
        min(max(hp_before, hp_after), displayed_hp)
    )

    if (
        target_side
        == TEXT_BATTLE_SIDE_0
    ):

        app.BATTLE_displayed_player_hp = (
            displayed_hp
        )

    else:

        app.BATTLE_displayed_opponent_hp = (
            displayed_hp
        )

    if drain_progress < 1.0:

        return

    app.BATTLE_damage_blink_visible = True

    if (
        target_side
        == TEXT_BATTLE_SIDE_0
    ):

        app.BATTLE_displayed_player_hp = (
            hp_after
        )

    else:

        app.BATTLE_displayed_opponent_hp = (
            hp_after
        )

    if (
        app.BATTLE_damage_end_hold_start_time
        == 0
    ):

        app.BATTLE_damage_end_hold_start_time = (
            current_time
        )

        return

    hold_elapsed_time = (
        current_time
        - app.BATTLE_damage_end_hold_start_time
    )

    if (
        hold_elapsed_time
        < NUM_BATTLE_DAMAGE_END_HOLD_DURATION
    ):

        return

    advance_battle_turn_event()

def update_BATTLE_FAINT():

    update_battle_text()

def update_BATTLE_FORCE_SWITCH():

    return

def update_BATTLE_AI_FORCE_SWITCH():

    fainted_side = (
        app.BATTLE_force_switch_side
    )

    fainted_index = (
        app.BATTLE_force_switch_fainted_index
    )

    if (
        fainted_side
        != TEXT_BATTLE_SIDE_1
    ):

        advance_battle_turn_event()

        return

    #
    # In multiplayer, SIDE_1 is the remote player. Wait for that
    # player to choose a replacement. The host will receive the
    # choice and broadcast the authoritative replacement.
    #

    if (
        app.connection_socket
        is not None
    ):

        app.BATTLE_waiting_reason = (
            "FORCED_SWITCH"
        )

        change_state(
            BATTLE_WAITING_FOR_OPPONENT
        )

        return

    #
    # Single-player opponent replacement.
    #

    replacement_index = (
        choose_ai_forced_replacement()
    )

    if replacement_index is None:

        advance_battle_turn_event()

        return

    inserted = (
        insert_forced_switch_event(
            side=TEXT_BATTLE_SIDE_1,
            from_index=fainted_index,
            to_index=replacement_index
        )
    )

    if not inserted:

        advance_battle_turn_event()

        return

    advance_battle_turn_event()

def update_BATTLE_WAITING_FOR_OPPONENT():

    if (
        app.connection_socket
        is None
    ):

        handle_multiplayer_disconnect()

        return

    for packet in recv_packets():

        packet_type = (
            packet.get(
                "type"
            )
        )

        if (
            packet_type
            in (
                "DISCONNECT",
                "NETWORK_ERROR"
            )
        ):

            handle_multiplayer_disconnect()

            return

        #
        # Ordinary turn action sent by the joiner.
        #

        if (
            packet_type
            == "BATTLE_ACTION"
        ):

            if not bool(
                app.connection_is_host
            ):

                continue

            remote_action = (
                packet.get(
                    "action"
                )
            )

            normalized_action = (
                normalize_battle_action(
                    TEXT_BATTLE_SIDE_1,
                    remote_action
                )
            )

            if normalized_action is None:

                continue

            app.BATTLE_opponent_pending_action = (
                normalized_action
            )

            continue

        #
        # Ordinary authoritative turn resolution sent by the host.
        #

        if (
            packet_type
            == "BATTLE_TURN_RESOLUTION"
        ):

            if bool(
                app.connection_is_host
            ):

                continue

            resolution = (
                packet.get(
                    "resolution"
                )
            )

            if not isinstance(
                resolution,
                dict
            ):

                continue

            turn_events = (
                resolution.get(
                    "events"
                )
            )

            if not isinstance(
                turn_events,
                list
            ):

                continue

            app.BATTLE_turn_resolution = (
                resolution
            )

            app.BATTLE_turn_actions = (
                resolution.get(
                    "ordered_actions",
                    []
                )
            )

            app.BATTLE_turn_events = (
                turn_events
            )

            app.BATTLE_turn_event_index = 0
            app.BATTLE_resolution_ready = True
            app.BATTLE_current_event = None

            app.BATTLE_waiting_reason = None

            change_state(
                BATTLE_PRESENT_NEXT_EVENT
            )

            return

        #
        # The joiner's local Pokemon fainted. The joiner sends its
        # selected replacement to the host. From the host's local
        # perspective, that Pokemon belongs to SIDE_1.
        #

        if (
            packet_type
            == "BATTLE_FORCED_SWITCH_CHOICE"
        ):

            if not bool(
                app.connection_is_host
            ):

                continue

            try:

                fainted_index = int(
                    packet.get(
                        "fainted_index"
                    )
                )

                replacement_index = int(
                    packet.get(
                        "replacement_index"
                    )
                )

            except (
                TypeError,
                ValueError
            ):

                continue

            replacement_indices = (
                get_battle_replacement_indices(
                    TEXT_BATTLE_SIDE_1
                )
            )

            if (
                replacement_index
                not in replacement_indices
            ):

                continue

            inserted = (
                insert_forced_switch_event(
                    side=TEXT_BATTLE_SIDE_1,
                    from_index=fainted_index,
                    to_index=replacement_index
                )
            )

            if not inserted:

                continue

            sent = (
                send_packet(
                    {
                        "type": (
                            "BATTLE_FORCED_SWITCH_RESOLUTION"
                        ),
                        "side": (
                            TEXT_BATTLE_SIDE_1
                        ),
                        "fainted_index": (
                            fainted_index
                        ),
                        "replacement_index": (
                            replacement_index
                        )
                    }
                )
            )

            if not sent:

                handle_multiplayer_disconnect()

                return

            app.BATTLE_waiting_reason = None

            advance_battle_turn_event()

            return

        #
        # The host broadcasts the authoritative replacement.
        #
        # Host SIDE_0 becomes joiner SIDE_1.
        # Host SIDE_1 becomes joiner SIDE_0.
        #

        if (
            packet_type
            == "BATTLE_FORCED_SWITCH_RESOLUTION"
        ):

            if bool(
                app.connection_is_host
            ):

                continue

            host_side = (
                packet.get(
                    "side"
                )
            )

            if (
                host_side
                == TEXT_BATTLE_SIDE_0
            ):

                local_side = (
                    TEXT_BATTLE_SIDE_1
                )

            elif (
                host_side
                == TEXT_BATTLE_SIDE_1
            ):

                local_side = (
                    TEXT_BATTLE_SIDE_0
                )

            else:

                continue

            try:

                fainted_index = int(
                    packet.get(
                        "fainted_index"
                    )
                )

                replacement_index = int(
                    packet.get(
                        "replacement_index"
                    )
                )

            except (
                TypeError,
                ValueError
            ):

                continue

            replacement_indices = (
                get_battle_replacement_indices(
                    local_side
                )
            )

            if (
                replacement_index
                not in replacement_indices
            ):

                continue

            inserted = (
                insert_forced_switch_event(
                    side=local_side,
                    from_index=fainted_index,
                    to_index=replacement_index
                )
            )

            if not inserted:

                continue

            app.BATTLE_waiting_reason = None

            advance_battle_turn_event()

            return

    #
    # A joiner never resolves an ordinary turn.
    #

    if not bool(
        app.connection_is_host
    ):

        return

    #
    # Forced replacement waiting is resolved only by one of the
    # forced-switch packets above. Do not attempt to build a new
    # ordinary turn while a replacement is pending.
    #

    if (
        app.BATTLE_waiting_reason
        == "FORCED_SWITCH"
    ):

        return

    #
    # Host ordinary-turn resolution.
    #

    if (
        app.BATTLE_player_pending_action
        is None
        or
        app.BATTLE_opponent_pending_action
        is None
    ):

        return

    turn_resolution = (
        build_battle_turn_resolution(
            app.BATTLE_player_pending_action,
            app.BATTLE_opponent_pending_action
        )
    )

    if turn_resolution is None:

        return

    app.BATTLE_turn_resolution = (
        turn_resolution
    )

    app.BATTLE_turn_actions = (
        turn_resolution.get(
            "ordered_actions",
            []
        )
    )

    app.BATTLE_resolution_ready = False
    app.BATTLE_waiting_reason = None

    change_state(
        BATTLE_RESOLVE_TURN
    )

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

    player_pokemon = (
        get_active_player_pokemon()
    )

    if player_pokemon is None:

        pokemon_name = (
            "POKEMON"
        )

    else:

        pokemon_name = str(
            player_pokemon.nickname
        ).upper()

    start_battle_text(
        f"GO! {pokemon_name}!"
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

    update_battle_text()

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



def swap_battle_resolution_side(
    side
):

    if (
        side
        == TEXT_BATTLE_SIDE_0
    ):

        return (
            TEXT_BATTLE_SIDE_1
        )

    if (
        side
        == TEXT_BATTLE_SIDE_1
    ):

        return (
            TEXT_BATTLE_SIDE_0
        )

    return side

def mirror_battle_turn_resolution(
    resolution
):

    if not isinstance(
        resolution,
        dict
    ):

        return None

    mirrored = (
        copy.deepcopy(
            resolution
        )
    )

    actions = (
        mirrored.get(
            "actions"
        )
    )

    if isinstance(
        actions,
        dict
    ):

        side_0_action = (
            actions.get(
                TEXT_BATTLE_SIDE_0
            )
        )

        side_1_action = (
            actions.get(
                TEXT_BATTLE_SIDE_1
            )
        )

        mirrored["actions"] = {
            TEXT_BATTLE_SIDE_0: (
                side_1_action
            ),
            TEXT_BATTLE_SIDE_1: (
                side_0_action
            )
        }

    ordered_actions = (
        mirrored.get(
            "ordered_actions",
            []
        )
    )

    if isinstance(
        ordered_actions,
        list
    ):

        for ordered_entry in ordered_actions:

            if not isinstance(
                ordered_entry,
                dict
            ):

                continue

            ordered_entry["side"] = (
                swap_battle_resolution_side(
                    ordered_entry.get(
                        "side"
                    )
                )
            )

    events = (
        mirrored.get(
            "events",
            []
        )
    )

    if isinstance(
        events,
        list
    ):

        for battle_event in events:

            if not isinstance(
                battle_event,
                dict
            ):

                continue

            for field_name in (
                "side",
                "source_side",
                "target_side"
            ):

                if (
                    field_name
                    not in battle_event
                ):

                    continue

                battle_event[
                    field_name
                ] = (
                    swap_battle_resolution_side(
                        battle_event.get(
                            field_name
                        )
                    )
                )

    state_after = (
        mirrored.get(
            "state_after"
        )
    )

    if isinstance(
        state_after,
        dict
    ):

        for state_name in (
            "leads",
            "hp",
            "stat_modifiers",
            "statuses",
            "bad_poison_counters",
            "sleep_counters"
        ):

            state_data = (
                state_after.get(
                    state_name
                )
            )

            if not isinstance(
                state_data,
                dict
            ):

                continue

            side_0_data = (
                state_data.get(
                    TEXT_BATTLE_SIDE_0
                )
            )

            side_1_data = (
                state_data.get(
                    TEXT_BATTLE_SIDE_1
                )
            )

            state_after[
                state_name
            ] = {
                TEXT_BATTLE_SIDE_0: (
                    side_1_data
                ),
                TEXT_BATTLE_SIDE_1: (
                    side_0_data
                )
            }

    battle_result = (
        mirrored.get(
            "battle_result"
        )
    )

    mirrored["battle_result"] = (
        swap_battle_resolution_side(
            battle_result
        )
    )

    return mirrored

def update_BATTLE_PRE_TURN():

    #
    # Check multiplayer connectivity without consuming
    # packets intended for other battle states.
    #

    if is_multiplayer_battle():

        if app.connection_socket is None:

            handle_multiplayer_disconnect()

            return

    #
    # Initialize the next command selection.
    #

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

def update_SINGLE_MENU():

    if app.SINGLE_MENU_reset_confirmation:

        app.SINGLE_MENU_reset_hold_start_time = 0

        return

    if not is_reset_save_hold_active():

        app.SINGLE_MENU_reset_hold_start_time = 0

        return

    current_time = (
        pygame.time.get_ticks()
    )

    if (
        app.SINGLE_MENU_reset_hold_start_time
        == 0
    ):

        app.SINGLE_MENU_reset_hold_start_time = (
            current_time
        )

        return

    held_time = (
        current_time
        - app.SINGLE_MENU_reset_hold_start_time
    )

    if held_time < 5000:

        return

    app.SINGLE_MENU_reset_hold_start_time = 0
    app.SINGLE_MENU_reset_confirmation = True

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

    if (
        app.connection_socket
        is not None
    ):

        if not app.BATTLE_END_initialized:

            app.BATTLE_END_index = 0

            app.BATTLE_rematch_local_choice = None
            app.BATTLE_rematch_remote_choice = None
            app.BATTLE_rematch_decision_sent = False

            app.BATTLE_END_initialized = True

        for packet in recv_packets():

            packet_type = (
                packet.get(
                    "type"
                )
            )

            if (
                packet_type
                in (
                    "DISCONNECT",
                    "NETWORK_ERROR"
                )
            ):

                disconnect()

                app.BATTLE_END_initialized = False

                change_state(
                    LAN_HOST_JOIN
                )

                return

            if (
                packet_type
                == "BATTLE_REMATCH_CHOICE"
                and
                bool(
                    app.connection_is_host
                )
            ):

                remote_choice = (
                    packet.get(
                        "choice"
                    )
                )

                if (
                    remote_choice
                    not in (
                        "REMATCH",
                        "QUIT"
                    )
                ):

                    continue

                app.BATTLE_rematch_remote_choice = (
                    remote_choice
                )

                continue

            if (
                packet_type
                == "BATTLE_REMATCH_DECISION"
                and
                not bool(
                    app.connection_is_host
                )
            ):

                decision = (
                    packet.get(
                        "decision"
                    )
                )

                if decision == "QUIT":

                    disconnect()

                    app.BATTLE_END_initialized = False

                    change_state(
                        LAN_HOST_JOIN
                    )

                    return

                if decision != "REMATCH":

                    continue

                start_LAN_rematch_team_select()

                return

        if not bool(
            app.connection_is_host
        ):

            return

        local_choice = (
            app.BATTLE_rematch_local_choice
        )

        remote_choice = (
            app.BATTLE_rematch_remote_choice
        )

        if (
            local_choice is None
            or
            remote_choice is None
        ):

            return

        if (
            local_choice
            == "QUIT"
            or
            remote_choice
            == "QUIT"
        ):

            decision = (
                "QUIT"
            )

        else:

            decision = (
                "REMATCH"
            )

        if not app.BATTLE_rematch_decision_sent:

            sent = (
                send_packet(
                    {
                        "type": (
                            "BATTLE_REMATCH_DECISION"
                        ),
                        "decision": (
                            decision
                        )
                    }
                )
            )

            if not sent:

                disconnect()

                app.BATTLE_END_initialized = False

                change_state(
                    LAN_HOST_JOIN
                )

                return

            app.BATTLE_rematch_decision_sent = True

        if decision == "QUIT":

            disconnect()

            app.BATTLE_END_initialized = False

            change_state(
                LAN_HOST_JOIN
            )

            return

        start_LAN_rematch_team_select()

        return

    battle_outcome = (
        app.BATTLE_outcome
    )

    player_won = (
        battle_outcome
        == TEXT_BATTLE_SIDE_0
    )

    app.battle_result = (
        battle_outcome
    )

    if (
        app.game_mode
        == "ENDLESS"
    ):

        if player_won:

            app.endless_wins += 1

            save_endless_record(
                app.endless_wins
            )

            start_next_endless_battle()

            app.player_lead = None
            app.opponent_lead = None

            change_state(
                TEAM_PREVIEW
            )

        else:

            app.endless_active = False
            app.endless_wins = 0

            app.player_lead = None
            app.opponent_lead = None

            change_state(
                SINGLE_MENU
            )

        return

    if (
        app.game_mode
        == "TOURNAMENT"
    ):

        if not player_won:

            app.tournament_active = False

            app.player_lead = None
            app.opponent_lead = None

            change_state(
                SINGLE_MENU
            )

            return

        app.tournament_round += 1

        app.player_lead = None
        app.opponent_lead = None

        if (
            app.tournament_round
            == 1
        ):

            app.tournament_semifinals = [

                "PLAYER",

                random.choice(
                    [
                        app.tournament_quarterfinals[
                            2
                        ],
                        app.tournament_quarterfinals[
                            3
                        ]
                    ]
                ),

                random.choice(
                    [
                        app.tournament_quarterfinals[
                            4
                        ],
                        app.tournament_quarterfinals[
                            5
                        ]
                    ]
                ),

                random.choice(
                    [
                        app.tournament_quarterfinals[
                            6
                        ],
                        app.tournament_quarterfinals[
                            7
                        ]
                    ]
                )
            ]

            change_state(
                SINGLE_BRACKET
            )

            return

        if (
            app.tournament_round
            == 2
        ):

            app.tournament_finals = [

                "PLAYER",

                random.choice(
                    [
                        app.tournament_semifinals[
                            2
                        ],
                        app.tournament_semifinals[
                            3
                        ]
                    ]
                )
            ]

            change_state(
                SINGLE_BRACKET
            )

            return

        if (
            app.tournament_round
            >= 3
        ):

            save_title()

            app.tournament_active = False

            change_state(
                SINGLE_MENU
            )

            return

    if (
        app.game_mode
        == "DEFEND_GYM"
    ):

        if player_won:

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
        app.opponent_lead = None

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
        and
        player_won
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

    app.player_lead = None
    app.opponent_lead = None

    app.restore_single_menu_trainer = True

    change_state(
        SINGLE_MENU_TRAINER
    )

def start_LAN_rematch_team_select():

    #
    # Preserve the active LAN connection, host role, receive
    # buffer, send buffer, and multiplayer transport.
    #
    # Clear all information belonging to the completed match.
    #

    app.player_team = None
    app.opponent_team = None

    app.player_lead = None
    app.opponent_lead = None

    app.selected_team_data = None
    app.selected_trainer_data = None

    app.opponent_name = None
    app.opponent_sprite = None

    #
    # Reset team-selection exchange.
    #

    app.TEAM_SELECT_team_sent = False
    app.TEAM_SELECT_opponent_team = None
    app.TEAM_SELECT_error = None

    app.TEAM_SELECT_index = 0
    app.TEAM_SELECT_scroll = 0

    app.TEAM_SELECT_preview_team = []

    app.TEAM_SELECT_selecting_pokemon = False
    app.TEAM_SELECT_pokemon_index = 0

    app.TEAM_SELECT_submenu = False
    app.TEAM_SELECT_submenu_index = 0

    app.TEAM_SELECT_restore_index = None
    app.TEAM_SELECT_restore_scroll = None

    app.restore_team_select = False

    #
    # Reset lead-selection exchange.
    #

    app.TEAM_PREVIEW_index = 0
    app.TEAM_PREVIEW_column = 0

    app.TEAM_PREVIEW_ready_sent = False
    app.TEAM_PREVIEW_opponent_ready = False

    app.TEAM_PREVIEW_return_state = (
        TEAM_SELECT
    )

    #
    # Reset completed-turn and presentation state.
    #

    app.BATTLE_player_pending_action = None
    app.BATTLE_opponent_pending_action = None

    app.BATTLE_turn_resolution = None
    app.BATTLE_turn_actions = []
    app.BATTLE_turn_events = []

    app.BATTLE_turn_event_index = 0
    app.BATTLE_resolution_ready = False
    app.BATTLE_current_event = None

    app.BATTLE_waiting_reason = None
    app.BATTLE_outcome = None
    app.battle_result = None

    app.BATTLE_initialized = False
    app.BATTLE_init_sent = False
    app.BATTLE_background_index = None

    #
    # Reset the rematch menu itself before leaving BATTLE_END.
    #

    app.BATTLE_END_index = 0
    app.BATTLE_END_initialized = False

    app.BATTLE_rematch_local_choice = None
    app.BATTLE_rematch_remote_choice = None
    app.BATTLE_rematch_decision_sent = False

    #
    # Keep the LAN connection alive and begin a fresh team-choice
    # exchange on both devices.
    #

    open_team_select(
        mode="BATTLE",
        return_state=LAN_HOST_JOIN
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
        app.TEAM_PREVIEW_ready_sent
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
                address[
                    0
                ]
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
        app.connection_send_buffer = b""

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
        app.connection_send_buffer = b""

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