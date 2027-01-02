from constants import *
from pkmn_species import *
from pkmn_move import *

def choose_ai_forced_replacement():

    opponent_team = (
        app.opponent_team
        or []
    )

    player_pokemon = (
        get_active_player_pokemon()
    )

    if player_pokemon is None:

        return None

    replacement_choices = []

    for pokemon_index, candidate in enumerate(
        opponent_team
    ):

        if candidate.is_fainted():

            continue

        replacement_choices.append(
            {
                "index": pokemon_index,
                "weight": (
                    evaluate_ai_switch_candidate(
                        candidate,
                        player_pokemon
                    )
                )
            }
        )

    if len(
        replacement_choices
    ) == 0:

        return None

    selected_index = (
        choose_weighted_ai_index(
            replacement_choices
        )
    )

    if selected_index is None:

        selected_index = (
            replacement_choices[
                0
            ][
                "index"
            ]
        )

    return selected_index

def insert_forced_switch_event(
    side,
    from_index,
    to_index
):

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

        return False

    switch_event = {
        "type": "SWITCH",
        "side": side,
        "from_index": from_index,
        "to_index": to_index,
        "pokemon_name": (
            team[
                to_index
            ].nickname
        ),
        "forced": True
    }

    insert_index = (
        app.BATTLE_turn_event_index
        + 1
    )

    app.BATTLE_turn_events.insert(
        insert_index,
        switch_event
    )

    if (
        isinstance(
            app.BATTLE_turn_resolution,
            dict
        )
    ):

        app.BATTLE_turn_resolution[
            "events"
        ] = (
            app.BATTLE_turn_events
        )

    return True

def get_ai_voluntary_switch_evaluation(
    active_pokemon,
    candidate,
    player_pokemon,
    active_best_damage_evaluation,
    active_player_threat_evaluation
):

    candidate_evaluation = (
        get_ai_switch_candidate_evaluation(
            candidate,
            player_pokemon
        )
    )

    candidate_damage = (
        candidate_evaluation[
            "expected_damage_percent"
        ]
    )

    candidate_incoming = (
        candidate_evaluation[
            "expected_incoming_percent"
        ]
    )

    candidate_expected_hp = (
        candidate_evaluation[
            "expected_hp_after"
        ]
    )

    candidate_guaranteed_ko = (
        candidate_evaluation[
            "guaranteed_ko"
        ]
    )

    active_damage = (
        active_best_damage_evaluation.get(
            "expected_percent",
            0.0
        )
    )

    active_incoming = (
        active_player_threat_evaluation.get(
            "expected_percent",
            0.0
        )
    )

    #
    # Reject a switch-in that is expected to faint while entering.
    #

    if (
        candidate_guaranteed_ko
        or
        candidate_expected_hp <= 0.0
    ):

        return {
            "eligible": False,
            "weight": 0.01,
            "offensive_route": False,
            "defensive_route": False,
            "defensive_improvement": 0.0,
            "candidate_evaluation": (
                candidate_evaluation
            )
        }

    try:

        candidate_speed = (
            candidate.get_effective_stat(
                "SPE"
            )
        )

    except (
        AttributeError,
        TypeError,
        ValueError
    ):

        candidate_speed = (
            candidate.speed
        )

    try:

        player_speed = (
            player_pokemon.get_effective_stat(
                "SPE"
            )
        )

    except (
        AttributeError,
        TypeError,
        ValueError
    ):

        player_speed = (
            player_pokemon.speed
        )

    candidate_is_faster = (
        candidate_speed
        > player_speed
    )

    #
    # Route 1:
    #
    # The switch-in survives, moves first next turn, and can deal
    # substantial damage.
    #

    offensive_route = (
        candidate_is_faster
        and
        candidate_damage >= 35.0
    )

    defensive_improvement = max(
        0.0,
        active_incoming
        - candidate_incoming
    )

    if active_incoming <= 0.0:

        defensive_ratio_ok = False

    else:

        defensive_ratio_ok = (
            candidate_incoming
            <= (
                active_incoming
                * 0.60
            )
        )

    #
    # Route 2:
    #
    # The active Pokemon is doing little damage and the candidate is
    # substantially safer against the player's current Pokemon.
    #

    defensive_route = (
        active_damage < 15.0
        and
        defensive_improvement >= 15.0
        and
        defensive_ratio_ok
    )

    eligible = (
        offensive_route
        or
        defensive_route
    )

    if not eligible:

        return {
            "eligible": False,
            "weight": 0.01,
            "offensive_route": (
                offensive_route
            ),
            "defensive_route": (
                defensive_route
            ),
            "defensive_improvement": (
                defensive_improvement
            ),
            "candidate_evaluation": (
                candidate_evaluation
            )
        }

    weight = (
        candidate_damage
        + max(
            0.0,
            candidate_expected_hp
        )
        * 0.50
        + candidate_evaluation[
            "remaining_hp_percent"
        ]
        * 0.10
        - 12.0
    )

    if offensive_route:

        weight += 12.0

    if defensive_route:

        weight += (
            defensive_improvement
            * 0.75
        )

    return {
        "eligible": True,
        "weight": max(
            0.01,
            weight
        ),
        "offensive_route": (
            offensive_route
        ),
        "defensive_route": (
            defensive_route
        ),
        "defensive_improvement": (
            defensive_improvement
        ),
        "candidate_evaluation": (
            candidate_evaluation
        )
    }

def choose_ai_battle_action():

    analysis = (
        get_enemy_ai_action_analysis()
    )

    if not isinstance(
        analysis,
        dict
    ):

        return None

    selected_action = (
        choose_enemy_ai_analysis_action(
            analysis
        )
    )

    if not isinstance(
        selected_action,
        dict
    ):

        return None

    action_type = str(
        selected_action.get(
            "type",
            ""
        )
    ).upper()

    try:

        selected_index = int(
            selected_action.get(
                "index"
            )
        )

    except (
        TypeError,
        ValueError
    ):

        return None

    if action_type == "SWITCH":

        app.BATTLE_ai_last_action_was_voluntary_switch = (
            True
        )

        return {
            "type": "SWITCH",
            "pokemon_index": selected_index
        }

    if action_type == "MOVE":

        opponent_lead = (
            analysis.get(
                "opponent_lead",
                app.opponent_lead
            )
        )

        if opponent_lead is None:

            opponent_lead = 0

        app.BATTLE_ai_last_action_was_voluntary_switch = (
            False
        )

        return {
            "type": "MOVE",
            "pokemon_index": opponent_lead,
            "move_index": selected_index
        }

    return None

def get_ai_best_damage_evaluation(
    attacker,
    defender,
    damage_only=False
):

    if (
        attacker is None
        or defender is None
    ):
        return None

    moves = attacker.moves[:4]

    if len(moves) == 0:
        return None

    best_evaluation = None
    best_move_index = None

    for move_index, move in enumerate(moves):

        if move.category not in ("Physical", "Special"):
            continue

        if damage_only:

            #
            # Evaluate raw damage without evaluating
            # secondary effects.
            #
            # This prevents recursive AI evaluations
            # when estimating an opponent's threat.
            #

            try:
                estimated_damage = calculate_damage(
                    attacker,
                    defender,
                    move,
                    0.925,
                    critical_hit=False
                )

            except Exception:
                estimated_damage = 0

            if defender.hp_max <= 0:
                estimated_percent = 0.0

            else:
                estimated_percent = (
                    estimated_damage
                    / defender.hp_max
                    * 100
                )

            evaluation = {
                "estimated_damage": estimated_damage,
                "estimated_percent": estimated_percent,
                "expected_percent": estimated_percent,
                "weight": estimated_percent
            }

        else:

            #
            # Normal AI evaluation remains unchanged.
            #

            evaluation = get_ai_damage_move_evaluation(
                attacker,
                defender,
                move
            )

        if (
            best_evaluation is None
            or evaluation["weight"] > best_evaluation["weight"]
        ):

            best_evaluation = evaluation
            best_move_index = move_index

    if best_evaluation is None:
        return None

    return {
        "move_index": best_move_index,
        "evaluation": best_evaluation
    }

def get_ai_move_evaluation(
    attacker,
    defender,
    move,
    defender_hp=None
):

    if (
        attacker is None
        or
        defender is None
        or
        move is None
    ):

        return {
            "kind": "INVALID",
            "min_percent": 0.0,
            "max_percent": 0.0,
            "average_percent": 0.0,
            "expected_percent": 0.0,
            "accuracy": 0,
            "possible_ko": False,
            "guaranteed_ko": False,
            "weight": 0.0,
            "applied_stages": 0
        }

    if (
        move.category
        == "Status"
    ):

        return (
            get_ai_status_move_evaluation(
                attacker,
                defender,
                move
            )
        )

    if (
        move.category
        not in (
            "Physical",
            "Special"
        )
    ):

        return {
            "kind": "UNSUPPORTED",
            "min_percent": 0.0,
            "max_percent": 0.0,
            "average_percent": 0.0,
            "expected_percent": 0.0,
            "accuracy": 0,
            "possible_ko": False,
            "guaranteed_ko": False,
            "weight": 0.01,
            "applied_stages": 0
        }

    return (
        get_ai_damage_move_evaluation(
            attacker,
            defender,
            move,
            defender_hp=defender_hp
        )
    )

def get_ai_paralysis_effect_evaluation(
    attacker,
    defender,
    move,
    minimum_roll_ko=False
):

    result = {
        "score": 0.0,
        "base_value": 0.0,
        "effect_chance": 0,
        "speed_reversal": False,
        "target_was_faster": False,
        "eligible": False,
        "reason": "NO_PARALYSIS_EFFECT"
    }

    if (
        attacker is None
        or
        defender is None
        or
        move is None
    ):

        result[
            "reason"
        ] = "INVALID"

        return result

    effects = getattr(
        move,
        "effects",
        []
    )

    if not isinstance(
        effects,
        list
    ):

        return result

    paralysis_effects = []

    for effect in effects:

        if not isinstance(
            effect,
            dict
        ):

            continue

        effect_type = str(
            effect.get(
                "effect",
                ""
            )
        ).strip().upper()

        requested_status = (
            normalize_ai_status(
                effect.get(
                    "status"
                )
            )
        )

        effect_target = str(
            effect.get(
                "target",
                ""
            )
        ).strip().upper()

        if (
            effect_type
            != "STATUS"
            or
            requested_status
            != "PARALYSIS"
            or
            effect_target
            != "OPPONENT"
        ):

            continue

        paralysis_effects.append(
            effect
        )

    if len(
        paralysis_effects
    ) == 0:

        return result

    if minimum_roll_ko:

        result[
            "reason"
        ] = "TARGET_KO"

        return result

    defender_status = (
        normalize_ai_status(
            getattr(
                defender,
                "status",
                None
            )
        )
    )

    if defender_status is not None:

        result[
            "reason"
        ] = "ALREADY_STATUS"

        return result

    try:

        defender_types = {
            str(
                type_name
            ).strip().upper()
            for type_name
            in defender.species.types
        }

    except (
        AttributeError,
        TypeError
    ):

        defender_types = set()

    #
    # Electric-type Pokemon cannot receive paralysis.
    #

    if "ELECTRIC" in defender_types:

        result[
            "reason"
        ] = "ELECTRIC_IMMUNE"

        return result

    eligible_effects = []

    for effect in paralysis_effects:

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
            in defender_types
        ):

            continue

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

        blocked_target_types = {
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

        if len(
            defender_types.intersection(
                blocked_target_types
            )
        ) > 0:

            continue

        eligible_effects.append(
            effect
        )

    if len(
        eligible_effects
    ) == 0:

        result[
            "reason"
        ] = "MOVE_IMMUNITY"

        return result

    try:

        attacker_speed = (
            attacker.get_effective_stat(
                "SPE"
            )
        )

    except (
        AttributeError,
        TypeError,
        ValueError
    ):

        attacker_speed = 1

    try:

        defender_speed_before = (
            defender.get_effective_stat(
                "SPE"
            )
        )

    except (
        AttributeError,
        TypeError,
        ValueError
    ):

        defender_speed_before = 1

    #
    # Do not construct or import Pokemon here.
    #
    # Paralysis halves effective Speed, so the AI can calculate the
    # projected Speed directly.
    #

    defender_speed_after = max(
        1,
        math.floor(
            defender_speed_before
            * 0.50
        )
    )

    target_was_faster = (
        defender_speed_before
        >= attacker_speed
    )

    speed_reversal = (
        defender_speed_before
        >= attacker_speed
        and
        defender_speed_after
        < attacker_speed
    )

    base_value = 8.0

    if speed_reversal:

        base_value += 18.0

    elif target_was_faster:

        base_value += 6.0

    effect_groups = {}

    for effect in eligible_effects:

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

    total_score = 0.0
    highest_effect_chance = 0

    for grouped_effects in effect_groups.values():

        if len(
            grouped_effects
        ) == 0:

            continue

        try:

            effect_chance = int(
                grouped_effects[
                    0
                ].get(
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

        highest_effect_chance = max(
            highest_effect_chance,
            effect_chance
        )

        total_score += (
            base_value
            * effect_chance
            / 100
        )

    result[
        "score"
    ] = total_score

    result[
        "base_value"
    ] = base_value

    result[
        "effect_chance"
    ] = highest_effect_chance

    result[
        "speed_reversal"
    ] = speed_reversal

    result[
        "target_was_faster"
    ] = target_was_faster

    result[
        "eligible"
    ] = True

    result[
        "reason"
    ] = None

    return result

def choose_weighted_ai_index(
    weighted_items
):

    if len(
        weighted_items
    ) == 0:

        return None

    ko_items = []

    for item in weighted_items:

        evaluation = (
            item.get(
                "evaluation"
            )
        )

        if not isinstance(
            evaluation,
            dict
        ):

            continue

        if (
            evaluation.get(
                "kind"
            )
            != "DAMAGE"
        ):

            continue

        if evaluation.get(
            "maximum_roll_ko",
            False
        ):

            ko_items.append(
                item
            )

    if len(
        ko_items
    ) > 0:

        best_accuracy = max(
            item[
                "evaluation"
            ].get(
                "accuracy",
                0
            )
            for item
            in ko_items
        )

        weighted_items = [
            item
            for item
            in ko_items
            if (
                item[
                    "evaluation"
                ].get(
                    "accuracy",
                    0
                )
                == best_accuracy
            )
        ]

    total_weight = sum(
        max(
            0.0,
            item[
                "weight"
            ]
        )
        for item
        in weighted_items
    )

    if total_weight <= 0:

        return random.choice(
            weighted_items
        )[
            "index"
        ]

    roll = (
        random.random()
        * total_weight
    )

    running_weight = 0.0

    for item in weighted_items:

        running_weight += max(
            0.0,
            item[
                "weight"
            ]
        )

        if roll <= running_weight:

            return (
                item[
                    "index"
                ]
            )

    return (
        weighted_items[
            -1
        ][
            "index"
        ]
    )

def get_enemy_ai_action_analysis():

    opponent_team = (
        app.opponent_team
        or
        []
    )

    player_team = (
        app.player_team
        or
        []
    )

    opponent_lead = (
        app.opponent_lead
    )

    if opponent_lead is None:

        opponent_lead = 0

    player_lead = (
        app.player_lead
    )

    if player_lead is None:

        player_lead = 0

    if not (
        0
        <= opponent_lead
        < len(
            opponent_team
        )
    ):

        return None

    if not (
        0
        <= player_lead
        < len(
            player_team
        )
    ):

        return None

    opponent_pokemon = (
        opponent_team[
            opponent_lead
        ]
    )

    player_pokemon = (
        player_team[
            player_lead
        ]
    )

    moves = list(
        opponent_pokemon.moves
    )

    if len(
        moves
    ) == 0:

        return None

    #
    # MOVE EVALUATION
    #
    # Every learned move receives its current live evaluation.
    #

    move_choices = []

    for move_index, move in enumerate(
        moves
    ):

        evaluation = (
            get_ai_move_evaluation(
                opponent_pokemon,
                player_pokemon,
                move
            )
        )

        try:

            weight = float(
                evaluation.get(
                    "weight",
                    0.0
                )
            )

        except (
            TypeError,
            ValueError
        ):

            weight = 0.0

        #
        # Focus Energy cannot be used successfully
        # while its critical-hit bonus is active.
        #

        critical_stage_active = (
            getattr(
                opponent_pokemon,
                "critical_stage_modifier",
                0
            )
            > 0
        )


        focus_energy_blocked = (
            critical_stage_active
            and
            any(
                isinstance(effect, dict)
                and
                effect.get("effect")
                == "CRITICAL_STAGE"
                for effect in getattr(
                    move,
                    "effects",
                    []
                )
            )
        )

        move_choices.append(
            {
                "type": "MOVE",
                "index": move_index,
                "move": move,
                "name": move.name,
                "weight": max(
                    0.0,
                    weight
                ),
                "evaluation": evaluation,
                "selectable": True,
                "removed_by_ko_filter": False,
                "conditional_probability": 0.0,
                "final_probability": 0.0,
                "focus_energy_blocked": focus_energy_blocked
            }
        )

    #
    # Remove moves that cannot currently
    # provide a useful action.
    #

    eligible_move_choices = [
        choice
        for choice in move_choices
        if not choice.get(
            "focus_energy_blocked",
            False
        )
    ]


    #
    # If every known move is blocked, preserve
    # an available action rather than producing
    # an empty move-selection list.
    #
    # Focus Energy may fail in this exceptional case.
    #

    if not eligible_move_choices:


        eligible_move_choices = list(
            move_choices
        )


    best_move_choice = max(
        eligible_move_choices,
        key=lambda choice: (
            choice[
                "weight"
            ]
        )
    )


    best_move_weight = (
        best_move_choice[
            "weight"
        ]
    )

    #
    # KO FILTER
    #
    # This exactly replaces the KO filtering that previously
    # occurred inside choose_weighted_ai_index().
    #
    # If one or more moves can knock out with their maximum damage
    # roll, only those KO moves remain selectable.
    #
    # If multiple KO moves remain, only the ones with the highest
    # accuracy remain selectable.
    #

    ko_move_choices = [
        choice
        for choice
        in eligible_move_choices
        if (
            choice[
                "evaluation"
            ].get(
                "kind"
            )
            == "DAMAGE"
            and
            choice[
                "evaluation"
            ].get(
                "maximum_roll_ko",
                False
            )
        )
    ]

    ko_filter_active = (
        len(
            ko_move_choices
        )
        > 0
    )

    best_ko_accuracy = None

    if ko_filter_active:

        best_ko_accuracy = max(
            choice[
                "evaluation"
            ].get(
                "accuracy",
                0
            )
            for choice
            in ko_move_choices
        )

        selectable_move_choices = [
            choice
            for choice
            in ko_move_choices
            if (
                choice[
                    "evaluation"
                ].get(
                    "accuracy",
                    0
                )
                == best_ko_accuracy
            )
        ]

    else:

        selectable_move_choices = list(
            eligible_move_choices
        )

    selectable_move_indices = {
        choice[
            "index"
        ]
        for choice
        in selectable_move_choices
    }

    for choice in move_choices:

        choice[
            "selectable"
        ] = (
            choice[
                "index"
            ]
            in selectable_move_indices
        )

        choice[
            "removed_by_ko_filter"
        ] = (
            not choice[
                "selectable"
            ]
            and
            not choice.get(
                "focus_energy_blocked",
                False
            )
        )

    total_move_weight = sum(
        choice[
            "weight"
        ]
        for choice
        in selectable_move_choices
    )

    if len(
        selectable_move_choices
    ) > 0:

        if total_move_weight <= 0.0:

            equal_move_probability = (
                1.0
                / len(
                    selectable_move_choices
                )
            )

            for choice in selectable_move_choices:

                choice[
                    "conditional_probability"
                ] = (
                    equal_move_probability
                )

        else:

            for choice in selectable_move_choices:

                choice[
                    "conditional_probability"
                ] = (
                    choice[
                        "weight"
                    ]
                    / total_move_weight
                )

    #
    # CURRENT ACTIVE MATCHUP
    #

    best_damage_choice = (
        get_ai_best_damage_evaluation(
            opponent_pokemon,
            player_pokemon
        )
    )

    if best_damage_choice is None:

        active_best_damage_evaluation = {
            "expected_percent": 0.0,
            "possible_ko": False,
            "guaranteed_ko": False
        }

    else:

        active_best_damage_evaluation = (
            best_damage_choice[
                "evaluation"
            ]
        )

    active_player_threat = (
        get_ai_best_damage_evaluation(
            player_pokemon,
            opponent_pokemon
        )
    )

    if active_player_threat is None:

        active_player_threat_evaluation = {
            "expected_percent": 0.0,
            "possible_ko": False,
            "guaranteed_ko": False
        }

    else:

        active_player_threat_evaluation = (
            active_player_threat[
                "evaluation"
            ]
        )

    switched_last_turn = bool(
        getattr(
            app,
            "BATTLE_ai_last_action_was_voluntary_switch",
            False
        )
    )

    #
    # SWITCH EVALUATION
    #

    switch_candidates = []

    for pokemon_index, candidate in enumerate(
        opponent_team
    ):

        if (
            pokemon_index
            == opponent_lead
            or
            candidate.is_fainted()
        ):

            continue

        switch_evaluation = (
            get_ai_voluntary_switch_evaluation(
                active_pokemon=(
                    opponent_pokemon
                ),
                candidate=candidate,
                player_pokemon=(
                    player_pokemon
                ),
                active_best_damage_evaluation=(
                    active_best_damage_evaluation
                ),
                active_player_threat_evaluation=(
                    active_player_threat_evaluation
                )
            )
        )

        try:

            switch_weight = float(
                switch_evaluation.get(
                    "weight",
                    0.0
                )
            )

        except (
            TypeError,
            ValueError
        ):

            switch_weight = 0.0

        switch_candidates.append(
            {
                "type": "SWITCH",
                "index": pokemon_index,
                "pokemon": candidate,
                "name": candidate.nickname,
                "eligible": bool(
                    switch_evaluation.get(
                        "eligible",
                        False
                    )
                ),
                "weight": max(
                    0.0,
                    switch_weight
                ),
                "evaluation": switch_evaluation,
                "offensive_route": bool(
                    switch_evaluation.get(
                        "offensive_route",
                        False
                    )
                ),
                "defensive_route": bool(
                    switch_evaluation.get(
                        "defensive_route",
                        False
                    )
                ),
                "defensive_improvement": (
                    switch_evaluation.get(
                        "defensive_improvement",
                        0.0
                    )
                ),
                "candidate_evaluation": (
                    switch_evaluation.get(
                        "candidate_evaluation",
                        {}
                    )
                ),
                "accepted": False,
                "conditional_probability": 0.0,
                "final_probability": 0.0
            }
        )

    if switched_last_turn:

        eligible_switch_candidates = []

    else:

        eligible_switch_candidates = [
            candidate
            for candidate
            in switch_candidates
            if candidate[
                "eligible"
            ]
        ]

    if len(
        eligible_switch_candidates
    ) > 0:

        best_switch_weight = max(
            candidate[
                "weight"
            ]
            for candidate
            in eligible_switch_candidates
        )

    else:

        best_switch_weight = 0.0

    switch_is_better = (
        len(
            eligible_switch_candidates
        )
        > 0
        and
        best_switch_weight
        >= (
            best_move_weight
            + 15.0
        )
    )

    #
    # SWITCH PROBABILITY
    #

    switch_probability = 0.05

    if active_player_threat_evaluation.get(
        "possible_ko",
        False
    ):

        switch_probability += 0.10

    if active_player_threat_evaluation.get(
        "guaranteed_ko",
        False
    ):

        switch_probability += 0.10

    if (
        active_best_damage_evaluation.get(
            "expected_percent",
            0.0
        )
        < 15.0
    ):

        switch_probability += 0.05

    if active_best_damage_evaluation.get(
        "possible_ko",
        False
    ):

        switch_probability *= 0.25

    switch_probability = max(
        0.0,
        min(
            0.25,
            switch_probability
        )
    )

    if (
        switched_last_turn
        or
        not switch_is_better
    ):

        switch_probability = 0.0

    accepted_switch_candidates = []

    if switch_probability > 0.0:

        accepted_switch_candidates = [
            candidate
            for candidate
            in eligible_switch_candidates
            if (
                candidate[
                    "weight"
                ]
                >= (
                    best_switch_weight
                    - 15.0
                )
            )
        ]

    total_switch_weight = sum(
        candidate[
            "weight"
        ]
        for candidate
        in accepted_switch_candidates
    )

    if len(
        accepted_switch_candidates
    ) == 0:

        switch_probability = 0.0

    elif total_switch_weight <= 0.0:

        equal_switch_probability = (
            1.0
            / len(
                accepted_switch_candidates
            )
        )

        for candidate in accepted_switch_candidates:

            candidate[
                "accepted"
            ] = True

            candidate[
                "conditional_probability"
            ] = (
                equal_switch_probability
            )

    else:

        for candidate in accepted_switch_candidates:

            candidate[
                "accepted"
            ] = True

            candidate[
                "conditional_probability"
            ] = (
                candidate[
                    "weight"
                ]
                / total_switch_weight
            )

    for candidate in accepted_switch_candidates:

        candidate[
            "final_probability"
        ] = (
            switch_probability
            * candidate[
                "conditional_probability"
            ]
        )

    #
    # FINAL MOVE PROBABILITIES
    #
    # Move probabilities occupy all probability not assigned to
    # switching.
    #

    move_probability_total = (
        1.0
        - switch_probability
    )

    for choice in selectable_move_choices:

        choice[
            "final_probability"
        ] = (
            move_probability_total
            * choice[
                "conditional_probability"
            ]
        )

    #
    # FLAT ACTION LIST
    #
    # This is now the sole authoritative list consumed by both
    # the real AI selector and the omniscient popup.
    #

    action_choices = []

    for choice in move_choices:

        if choice[
            "final_probability"
        ] <= 0.0:

            continue

        action_choices.append(
            {
                "type": "MOVE",
                "index": choice[
                    "index"
                ],
                "name": choice[
                    "name"
                ],
                "probability": choice[
                    "final_probability"
                ],
                "weight": choice[
                    "weight"
                ],
                "source": choice
            }
        )

    for candidate in switch_candidates:

        if candidate[
            "final_probability"
        ] <= 0.0:

            continue

        action_choices.append(
            {
                "type": "SWITCH",
                "index": candidate[
                    "index"
                ],
                "name": candidate[
                    "name"
                ],
                "probability": candidate[
                    "final_probability"
                ],
                "weight": candidate[
                    "weight"
                ],
                "source": candidate
            }
        )

    total_probability = sum(
        action[
            "probability"
        ]
        for action
        in action_choices
    )

    #
    # Correct only tiny floating-point drift.
    #
    # All displayed and selected probabilities come from the same
    # normalized action list.
    #

    if total_probability > 0.0:

        for action in action_choices:

            action[
                "probability"
            ] = (
                action[
                    "probability"
                ]
                / total_probability
            )

        for action in action_choices:

            source = (
                action[
                    "source"
                ]
            )

            source[
                "final_probability"
            ] = (
                action[
                    "probability"
                ]
            )

        total_probability = sum(
            action[
                "probability"
            ]
            for action
            in action_choices
        )

    return {
        "opponent_pokemon": opponent_pokemon,
        "player_pokemon": player_pokemon,
        "opponent_lead": opponent_lead,
        "player_lead": player_lead,
        "move_choices": move_choices,
        "switch_candidates": switch_candidates,
        "action_choices": action_choices,
        "best_move_weight": best_move_weight,
        "ko_filter_active": ko_filter_active,
        "best_ko_accuracy": best_ko_accuracy,
        "switched_last_turn": switched_last_turn,
        "switching_blocked": switched_last_turn,
        "switch_is_better": switch_is_better,
        "switch_probability": switch_probability,
        "best_switch_weight": best_switch_weight,
        "total_probability": total_probability,
        "active_best_damage_evaluation": (
            active_best_damage_evaluation
        ),
        "active_player_threat_evaluation": (
            active_player_threat_evaluation
        )
    }

def choose_enemy_ai_analysis_action(
    analysis
):

    if not isinstance(
        analysis,
        dict
    ):

        return None

    action_choices = (
        analysis.get(
            "action_choices",
            []
        )
    )

    if not isinstance(
        action_choices,
        list
    ):

        return None

    selectable_actions = [
        action
        for action
        in action_choices
        if (
            isinstance(
                action,
                dict
            )
            and
            action.get(
                "probability",
                0.0
            )
            > 0.0
        )
    ]

    if len(
        selectable_actions
    ) == 0:

        return None

    total_probability = sum(
        max(
            0.0,
            action.get(
                "probability",
                0.0
            )
        )
        for action
        in selectable_actions
    )

    if total_probability <= 0.0:

        return random.choice(
            selectable_actions
        )

    roll = (
        random.random()
        * total_probability
    )

    running_probability = 0.0

    for action in selectable_actions:

        running_probability += max(
            0.0,
            action.get(
                "probability",
                0.0
            )
        )

        if roll <= running_probability:

            return action

    return (
        selectable_actions[
            -1
        ]
    )

def get_ai_move_accuracy(
    attacker,
    defender,
    move
):

    if move is None:

        return 0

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
    # the standard accuracy calculation.
    #
    # This includes self-targeted Status moves such as buffs.
    #

    if base_accuracy == 0:

        return 100

    if (
        attacker is None
        or
        defender is None
    ):

        return base_accuracy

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

    net_stage = max(
        -6,
        min(
            6,
            accuracy_stage
            - evasion_stage
        )
    )

    if net_stage >= 0:

        multiplier = (
            (
                3
                + net_stage
            )
            / 3
        )

    else:

        multiplier = (
            3
            / (
                3
                + abs(
                    net_stage
                )
            )
        )

    effective_accuracy = round(
        base_accuracy
        * multiplier
    )

    return max(
        0,
        min(
            100,
            effective_accuracy
        )
    )

def get_ai_stat_move_evaluation(
    attacker,
    defender,
    move
):

    simulated_attacker = (
        copy.copy(
            attacker
        )
    )

    simulated_defender = (
        copy.copy(
            defender
        )
    )

    applied_stage_total = 0
    useful_stat_effect_count = 0

    attacker_speed_changed = False
    defender_speed_changed = False

    accuracy_or_evasion_changed = False

    effects = getattr(
        move,
        "effects",
        []
    )

    if not isinstance(
        effects,
        list
    ):

        effects = []

    for effect in effects:

        if not isinstance(
            effect,
            dict
        ):

            continue

        if (
            str(
                effect.get(
                    "effect",
                    ""
                )
            ).strip().upper()
            != "STAT_STAGE"
        ):

            continue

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

        if chance != 100:

            continue

        effect_target = str(
            effect.get(
                "target",
                ""
            )
        ).strip().upper()

        stat_name = str(
            effect.get(
                "stat",
                ""
            )
        ).strip().upper()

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

            continue

        if effect_target == "SELF":

            target_pokemon = (
                simulated_attacker
            )

        elif effect_target == "OPPONENT":

            target_pokemon = (
                simulated_defender
            )

        else:

            continue

        try:

            old_stage = (
                target_pokemon.get_stat_modifier(
                    stat_name
                )
            )

        except (
            AttributeError,
            TypeError,
            ValueError
        ):

            continue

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

        if applied_stages == 0:

            continue

        target_pokemon.set_stat_modifier(
            stat_name,
            new_stage
        )

        useful_stat_effect_count += 1

        applied_stage_total += abs(
            applied_stages
        )

        if stat_name == "SPE":

            if effect_target == "SELF":

                attacker_speed_changed = True

            else:

                defender_speed_changed = True

        if stat_name in (
            "ACC",
            "EVA"
        ):

            accuracy_or_evasion_changed = True

    #
    # Calculate the paralysis value separately from stat stages.
    #

    paralysis_evaluation = (
        get_ai_paralysis_effect_evaluation(
            attacker=attacker,
            defender=defender,
            move=move,
            minimum_roll_ko=False
        )
    )

    paralysis_score = (
        paralysis_evaluation[
            "score"
        ]
    )

    has_useful_paralysis_effect = (
        paralysis_score
        > 0.0
    )

    #
    # AI outgoing damage before and after the simulated stat move.
    #

    damage_before = (
        get_ai_best_damage_evaluation(
            attacker,
            defender
        )
    )

    damage_after = (
        get_ai_best_damage_evaluation(
            simulated_attacker,
            simulated_defender
        )
    )

    if damage_before is None:

        damage_before_percent = 0.0
        immediate_possible_ko = False
        immediate_guaranteed_ko = False

    else:

        damage_before_percent = (
            damage_before[
                "evaluation"
            ][
                "expected_percent"
            ]
        )

        immediate_possible_ko = (
            damage_before[
                "evaluation"
            ][
                "possible_ko"
            ]
        )

        immediate_guaranteed_ko = (
            damage_before[
                "evaluation"
            ][
                "guaranteed_ko"
            ]
        )

    if damage_after is None:

        damage_after_percent = 0.0

    else:

        damage_after_percent = (
            damage_after[
                "evaluation"
            ][
                "expected_percent"
            ]
        )

    offensive_gain = max(
        0.0,
        damage_after_percent
        - damage_before_percent
    )

    #
    # Player outgoing damage before and after the simulated stat
    # move.
    #

    threat_before = (
        get_ai_best_damage_evaluation(
            defender,
            attacker
        )
    )

    threat_after = (
        get_ai_best_damage_evaluation(
            simulated_defender,
            simulated_attacker
        )
    )

    if threat_before is None:

        incoming_before_percent = 0.0
        incoming_possible_ko = False
        incoming_guaranteed_ko = False

    else:

        incoming_before_percent = (
            threat_before[
                "evaluation"
            ][
                "expected_percent"
            ]
        )

        incoming_possible_ko = (
            threat_before[
                "evaluation"
            ][
                "possible_ko"
            ]
        )

        incoming_guaranteed_ko = (
            threat_before[
                "evaluation"
            ][
                "guaranteed_ko"
            ]
        )

    if threat_after is None:

        incoming_after_percent = 0.0

    else:

        incoming_after_percent = (
            threat_after[
                "evaluation"
            ][
                "expected_percent"
            ]
        )

    defensive_gain = max(
        0.0,
        incoming_before_percent
        - incoming_after_percent
    )

    #
    # Speed-stage value.
    #

    speed_order_gain = 0.0

    if (
        attacker_speed_changed
        or
        defender_speed_changed
    ):

        old_attacker_speed = (
            attacker.get_effective_stat(
                "SPE"
            )
        )

        old_defender_speed = (
            defender.get_effective_stat(
                "SPE"
            )
        )

        new_attacker_speed = (
            simulated_attacker.get_effective_stat(
                "SPE"
            )
        )

        new_defender_speed = (
            simulated_defender.get_effective_stat(
                "SPE"
            )
        )

        if (
            old_attacker_speed
            <= old_defender_speed
            and
            new_attacker_speed
            > new_defender_speed
        ):

            speed_order_gain = 18.0

        elif (
            new_attacker_speed
            > old_attacker_speed
            or
            new_defender_speed
            < old_defender_speed
        ):

            speed_order_gain = 5.0

    if accuracy_or_evasion_changed:

        accuracy_evasion_bonus = (
            applied_stage_total
            * 2.0
        )

    else:

        accuracy_evasion_bonus = 0.0

    if useful_stat_effect_count > 0:

        stat_setup_score = (
            4.0
            + applied_stage_total
            * 4.0
            + offensive_gain
            * 0.90
            + defensive_gain
            * 0.75
            + speed_order_gain
            + accuracy_evasion_bonus
        )

    else:

        stat_setup_score = 0.0

    setup_score = (
        stat_setup_score
        + paralysis_score
    )

    if (
        useful_stat_effect_count == 0
        and
        not has_useful_paralysis_effect
    ):

        move_accuracy = (
            get_ai_move_accuracy(
                attacker,
                defender,
                move
            )
        )

        return {
            "kind": "STAT",
            "min_percent": 0.0,
            "max_percent": 0.0,
            "average_percent": 0.0,
            "expected_percent": 0.0,
            "accuracy": move_accuracy,
            "possible_ko": False,
            "guaranteed_ko": False,
            "weight": 0.01,
            "applied_stages": 0,
            "paralysis_score": 0.0,
            "paralysis_evaluation": (
                paralysis_evaluation
            )
        }

    move_accuracy = (
        get_ai_move_accuracy(
            attacker,
            defender,
            move
        )
    )

    setup_score *= (
        move_accuracy
        / 100
    )

    #
    # Avoid setup/status moves when the AI is in immediate danger.
    #

    if incoming_guaranteed_ko:

        setup_score *= 0.08

    elif incoming_possible_ko:

        setup_score *= 0.35

    elif incoming_before_percent >= 70.0:

        setup_score *= 0.55

    elif incoming_before_percent >= 45.0:

        setup_score *= 0.75

    #
    # Avoid setup/status moves when an immediate damaging KO is
    # already available.
    #

    if immediate_guaranteed_ko:

        setup_score *= 0.08

    elif immediate_possible_ko:

        setup_score *= 0.35

    if attacker.hp_max <= 0:

        attacker_hp_percent = 0.0

    else:

        attacker_hp_percent = (
            attacker.hp_current
            / attacker.hp_max
            * 100
        )

    if attacker_hp_percent <= 10.0:

        setup_score *= 0.25

    elif attacker_hp_percent <= 25.0:

        setup_score *= 0.55

    setup_score = max(
        0.01,
        setup_score
    )

    return {
        "kind": "STAT",
        "min_percent": 0.0,
        "max_percent": 0.0,
        "average_percent": 0.0,
        "expected_percent": setup_score,
        "accuracy": move_accuracy,
        "possible_ko": False,
        "guaranteed_ko": False,
        "weight": setup_score,
        "applied_stages": (
            applied_stage_total
        ),
        "stat_setup_score": (
            stat_setup_score
        ),
        "paralysis_score": (
            paralysis_score
        ),
        "paralysis_evaluation": (
            paralysis_evaluation
        )
    }

def get_ai_poison_effect_evaluation(
    attacker,
    defender,
    move,
    minimum_roll_ko=False
):

    result = {
        "score": 0.0,
        "base_value": 0.0,
        "effect_chance": 0,
        "eligible": False,
        "reason": "NO_POISON_EFFECT"
    }

    if (
        attacker is None
        or
        defender is None
        or
        move is None
    ):

        result[
            "reason"
        ] = "INVALID"

        return result

    effects = getattr(
        move,
        "effects",
        []
    )

    if not isinstance(
        effects,
        list
    ):

        return result

    poison_effects = []

    for effect in effects:

        if not isinstance(
            effect,
            dict
        ):

            continue

        effect_type = str(
            effect.get(
                "effect",
                ""
            )
        ).strip().upper()

        requested_status = (
            normalize_ai_status(
                effect.get(
                    "status"
                )
            )
        )

        effect_target = str(
            effect.get(
                "target",
                ""
            )
        ).strip().upper()

        if (
            effect_type
            != "STATUS"
            or
            requested_status
            != "POISON"
            or
            effect_target
            != "OPPONENT"
        ):

            continue

        poison_effects.append(
            effect
        )

    if len(
        poison_effects
    ) == 0:

        return result

    #
    # An opponent-targeted poison effect cannot matter if the
    # damaging move's minimum roll already knocks out the target.
    #

    if minimum_roll_ko:

        result[
            "reason"
        ] = "TARGET_KO"

        return result

    defender_status = (
        normalize_ai_status(
            getattr(
                defender,
                "status",
                None
            )
        )
    )

    if defender_status is not None:

        result[
            "reason"
        ] = "ALREADY_STATUS"

        return result

    try:

        defender_types = {
            str(
                type_name
            ).strip().upper()
            for type_name
            in defender.species.types
        }

    except (
        AttributeError,
        TypeError
    ):

        defender_types = set()

    #
    # Poison- and Steel-type Pokemon cannot receive poison.
    #

    if "POISON" in defender_types:

        result[
            "reason"
        ] = "POISON_IMMUNE"

        return result

    if "STEEL" in defender_types:

        result[
            "reason"
        ] = "STEEL_IMMUNE"

        return result

    eligible_effects = []

    for effect in poison_effects:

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
            in defender_types
        ):

            continue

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

        blocked_target_types = {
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

        if len(
            defender_types.intersection(
                blocked_target_types
            )
        ) > 0:

            continue

        eligible_effects.append(
            effect
        )

    if len(
        eligible_effects
    ) == 0:

        result[
            "reason"
        ] = "MOVE_IMMUNITY"

        return result

    if defender.hp_max <= 0:

        defender_hp_percent = 0.0

    else:

        defender_hp_percent = (
            defender.hp_current
            / defender.hp_max
            * 100
        )

    #
    # Normal poison deals 12.5% maximum HP at the end of each
    # turn. The AI values roughly two future poison ticks.
    #
    # Low-HP targets receive less poison value because direct
    # damage is more likely to finish them before poison matters.
    #

    if defender_hp_percent > 50.0:

        base_value = 25.0

    elif defender_hp_percent > 25.0:

        base_value = 16.0

    elif defender_hp_percent > 12.5:

        base_value = 8.0

    else:

        base_value = 3.0

    effect_groups = {}

    for effect in eligible_effects:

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

    total_score = 0.0
    highest_effect_chance = 0

    for grouped_effects in effect_groups.values():

        if len(
            grouped_effects
        ) == 0:

            continue

        try:

            effect_chance = int(
                grouped_effects[
                    0
                ].get(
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

        highest_effect_chance = max(
            highest_effect_chance,
            effect_chance
        )

        total_score += (
            base_value
            * effect_chance
            / 100
        )

    result[
        "score"
    ] = total_score

    result[
        "base_value"
    ] = base_value

    result[
        "effect_chance"
    ] = highest_effect_chance

    result[
        "eligible"
    ] = True

    result[
        "reason"
    ] = None

    return result

def get_ai_stat_stage_effect_score(
    attacker,
    defender,
    move,
    minimum_roll_ko
):

    result = {
        "score": 0.0,
        "expected_stages": 0.0
    }

    effects = getattr(
        move,
        "effects",
        []
    )

    if not isinstance(
        effects,
        list
    ):

        return result

    stat_stage_values = {
        "ATK": 4.5,
        "DEF": 3.5,
        "SPA": 4.5,
        "SPD": 3.5,
        "SPE": 3.0,
        "ACC": 3.5,
        "EVA": 3.5
    }

    effect_groups = {}

    for effect in effects:

        if not isinstance(
            effect,
            dict
        ):

            continue

        if (
            str(
                effect.get(
                    "effect",
                    ""
                )
            ).strip().upper()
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

    total_score = 0.0
    expected_stages = 0.0

    for grouped_effects in effect_groups.values():

        if len(
            grouped_effects
        ) == 0:

            continue

        try:

            effect_chance = int(
                grouped_effects[
                    0
                ].get(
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

        chance_multiplier = (
            effect_chance
            / 100
        )

        group_score = 0.0
        group_stage_total = 0

        for effect in grouped_effects:

            effect_target = str(
                effect.get(
                    "target",
                    ""
                )
            ).strip().upper()

            stat_name = str(
                effect.get(
                    "stat",
                    ""
                )
            ).strip().upper()

            if stat_name not in stat_stage_values:

                continue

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

                continue

            if effect_target == "SELF":

                target_pokemon = (
                    attacker
                )

            elif effect_target == "OPPONENT":

                target_pokemon = (
                    defender
                )

            else:

                continue

            try:

                old_stage = int(
                    target_pokemon.get_stat_modifier(
                        stat_name
                    )
                )

            except (
                AttributeError,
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

            if applied_stages == 0:

                continue

            stage_value = (
                stat_stage_values[
                    stat_name
                ]
                * abs(
                    applied_stages
                )
            )

            if effect_target == "SELF":

                if applied_stages > 0:

                    signed_value = (
                        stage_value
                    )

                else:

                    signed_value = (
                        -stage_value
                    )

                if minimum_roll_ko:

                    signed_value *= 0.35

            else:

                if applied_stages < 0:

                    signed_value = (
                        stage_value
                    )

                else:

                    signed_value = (
                        -stage_value
                    )

                if minimum_roll_ko:

                    signed_value = 0.0

            group_score += (
                signed_value
            )

            group_stage_total += abs(
                applied_stages
            )

        total_score += (
            group_score
            * chance_multiplier
        )

        expected_stages += (
            group_stage_total
            * chance_multiplier
        )

    result[
        "score"
    ] = total_score

    result[
        "expected_stages"
    ] = expected_stages

    return result

def normalize_ai_status(
    status
):

    if status is None:

        return None

    status = str(
        status
    ).strip().upper()

    status_aliases = {
        "": None,
        "NONE": None,
        "NO STATUS": None,

        "PAR": "PARALYSIS",
        "PARALYZED": "PARALYSIS",
        "PARALYSED": "PARALYSIS",
        "PARALYSIS": "PARALYSIS",

        "BRN": "BURN",
        "BURNED": "BURN",
        "BURNT": "BURN",
        "BURN": "BURN",

        "PSN": "POISON",
        "POISONED": "POISON",
        "POISON": "POISON",

        "TOX": "BAD_POISON",
        "TOXIC": "BAD_POISON",
        "BADLY POISONED": "BAD_POISON",
        "BAD_POISON": "BAD_POISON",

        "SLP": "SLEEP",
        "ASLEEP": "SLEEP",
        "SLEEP": "SLEEP",

        "FRZ": "FREEZE",
        "FROZEN": "FREEZE",
        "FREEZE": "FREEZE"
    }

    return status_aliases.get(
        status
    )

def get_damage_stat_with_critical_rules(
    pokemon,
    stat_name,
    critical_hit,
    attacker_stat
):

    stat_attributes = {
        "ATK": "attack",
        "DEF": "defense",
        "SPA": "special_attack",
        "SPD": "special_defense"
    }

    attribute_name = (
        stat_attributes.get(
            stat_name
        )
    )

    if attribute_name is None:

        raise ValueError(
            (
                "Invalid damage stat: "
                f"{stat_name}"
            )
        )

    base_value = int(
        getattr(
            pokemon,
            attribute_name
        )
    )

    try:

        modifier = int(
            pokemon.get_stat_modifier(
                stat_name
            )
        )

    except (
        AttributeError,
        TypeError,
        ValueError
    ):

        modifier = 0

    modifier = max(
        -6,
        min(
            6,
            modifier
        )
    )

    #
    # A critical hit ignores:
    #
    # - negative offensive stages on the attacker;
    # - positive defensive stages on the defender.
    #
    # Beneficial offensive stages and harmful defensive stages
    # continue to apply.
    #

    if critical_hit:

        if (
            attacker_stat
            and
            modifier < 0
        ):

            modifier = 0

        elif (
            not attacker_stat
            and
            modifier > 0
        ):

            modifier = 0

    if modifier >= 0:

        multiplier = (
            (
                2
                + modifier
            )
            / 2
        )

    else:

        multiplier = (
            2
            / (
                2
                + abs(
                    modifier
                )
            )
        )

    return max(
        1,
        math.floor(
            base_value
            * multiplier
        )
    )

def get_ai_damage_move_evaluation(
    attacker,
    defender,
    move,
    defender_hp=None
):

    #
    # Critical hits are not considered by the AI.
    #

    try:

        minimum_damage = (
            calculate_damage(
                attacker,
                defender,
                move,
                0.85,
                critical_hit=False
            )
        )

        estimated_damage = (
            calculate_damage(
                attacker,
                defender,
                move,
                0.925,
                critical_hit=False
            )
        )

        maximum_damage = (
            calculate_damage(
                attacker,
                defender,
                move,
                1.0,
                critical_hit=False
            )
        )

    except Exception:

        minimum_damage = 0
        estimated_damage = 0
        maximum_damage = 0

    if defender.hp_max <= 0:

        minimum_percent = 0.0
        estimated_percent = 0.0
        maximum_percent = 0.0

    else:

        minimum_percent = (
            minimum_damage
            / defender.hp_max
            * 100
        )

        estimated_percent = (
            estimated_damage
            / defender.hp_max
            * 100
        )

        maximum_percent = (
            maximum_damage
            / defender.hp_max
            * 100
        )

    accuracy = (
        get_ai_move_accuracy(
            attacker,
            defender,
            move
        )
    )

    if defender_hp is None:

        defender_hp = (
            defender.hp_current
        )

    try:

        defender_hp = int(
            defender_hp
        )

    except (
        TypeError,
        ValueError
    ):

        defender_hp = 0

    defender_hp = max(
        0,
        defender_hp
    )

    if defender.hp_max <= 0:

        remaining_hp_percent = 0.0

    else:

        remaining_hp_percent = (
            defender_hp
            / defender.hp_max
            * 100
        )

    #
    # KO checks compare damage in HP with current HP.
    #

    maximum_roll_ko = (
        accuracy > 0
        and
        maximum_damage
        >= defender_hp
    )

    estimated_roll_ko = (
        accuracy > 0
        and
        estimated_damage
        >= defender_hp
    )

    minimum_roll_ko = (
        accuracy > 0
        and
        minimum_damage
        >= defender_hp
    )

    guaranteed_ko = (
        accuracy >= 100
        and
        minimum_roll_ko
    )

    stat_effect_evaluation = (
        get_ai_damage_move_stat_effect_score(
            attacker=attacker,
            defender=defender,
            move=move,
            minimum_roll_ko=(
                minimum_roll_ko
            )
        )
    )

    stat_effect_score = (
        stat_effect_evaluation[
            "score"
        ]
    )

    expected_applied_stages = (
        stat_effect_evaluation[
            "expected_stages"
        ]
    )

    base_weight = (
        estimated_percent
        + stat_effect_score
    )

    #
    # Any move capable of knocking out with its maximum damage roll
    # receives a large KO weight.
    #
    # Accuracy distinguishes moves inside this KO group.
    #

    if maximum_roll_ko:

        weight = (
            200.0
            + accuracy
        )

    else:

        #
        # When no KO is available, damage and useful side effects
        # determine the weight.
        #
        # Accuracy does not directly reduce or increase this score.
        #

        weight = (
            base_weight
        )

    weight = max(
        0.1,
        weight
    )

    return {
        "kind": "DAMAGE",
        "min_percent": minimum_percent,
        "max_percent": maximum_percent,
        "average_percent": (
            estimated_percent
        ),
        "expected_percent": (
            estimated_percent
        ),
        "estimated_percent": (
            estimated_percent
        ),
        "minimum_damage": (
            minimum_damage
        ),
        "estimated_damage": (
            estimated_damage
        ),
        "maximum_damage": (
            maximum_damage
        ),
        "remaining_hp": defender_hp,
        "remaining_hp_percent": (
            remaining_hp_percent
        ),
        "accuracy": accuracy,
        "possible_ko": (
            maximum_roll_ko
        ),
        "projected_ko": (
            estimated_roll_ko
        ),
        "maximum_roll_ko": (
            maximum_roll_ko
        ),
        "estimated_roll_ko": (
            estimated_roll_ko
        ),
        "minimum_roll_ko": (
            minimum_roll_ko
        ),
        "guaranteed_ko": (
            guaranteed_ko
        ),
        "weight": weight,
        "applied_stages": 0,
        "expected_applied_stages": (
            expected_applied_stages
        ),
        "stat_effect_score": (
            stat_effect_score
        )
    }

def get_ai_critical_stage_move_evaluation(
    attacker,
    defender,
    move
):


    def critical_chance(stage):


        stage = max(
            0,
            min(
                3,
                stage
            )
        )


        if stage >= 3:
            return 1.0


        return {
            0: 1.0 / 24.0,
            1: 1.0 / 8.0,
            2: 1.0 / 2.0
        }[stage]


    try:


        current_bonus = int(
            getattr(
                attacker,
                "critical_stage_modifier",
                0
            )
        )


    except (
        TypeError,
        ValueError
    ):


        current_bonus = 0


    current_bonus = max(
        0,
        min(
            2,
            current_bonus
        )
    )


    #
    # Calculate the expected improvement in damage
    # from the critical-hit bonus.
    #
    # Ordinary AI damage evaluations remain unchanged.
    #


    best_damage_gain = 0.0
    best_expected_damage = 0.0
    damaging_move_count = 0


    for candidate_move in attacker.moves:


        if candidate_move.category not in (
            "Physical",
            "Special"
        ):


            continue


        if candidate_move.power <= 0:


            continue


        damaging_move_count += 1


        normal_damage = calculate_damage(
            attacker,
            defender,
            candidate_move,
            0.925,
            critical_hit=False
        )


        critical_damage = calculate_damage(
            attacker,
            defender,
            candidate_move,
            0.925,
            critical_hit=True
        )


        try:


            move_stage = int(
                getattr(
                    candidate_move,
                    "critical_stage",
                    0
                )
            )


        except (
            TypeError,
            ValueError
        ):


            move_stage = 0


        always_critical = bool(
            getattr(
                candidate_move,
                "always_critical",
                False
            )
        )


        if always_critical:


            current_chance = 1.0
            focused_chance = 1.0


        else:


            current_chance = critical_chance(
                move_stage + current_bonus
            )


            focused_chance = critical_chance(
                move_stage + 2
            )


        expected_before = (
            normal_damage
            * (1.0 - current_chance)
            + critical_damage
            * current_chance
        )


        expected_after = (
            normal_damage
            * (1.0 - focused_chance)
            + critical_damage
            * focused_chance
        )


        accuracy = get_ai_move_accuracy(
            attacker,
            defender,
            candidate_move
        )


        damage_gain = max(
            0.0,
            expected_after - expected_before
        )


        damage_gain *= (
            accuracy / 100.0
        )


        if defender.hp_max > 0:


            damage_gain_percent = (
                damage_gain
                / defender.hp_max
                * 100.0
            )


            expected_damage_percent = (
                expected_after
                / defender.hp_max
                * 100.0
            )


        else:


            damage_gain_percent = 0.0
            expected_damage_percent = 0.0


        best_damage_gain = max(
            best_damage_gain,
            damage_gain_percent
        )


        best_expected_damage = max(
            best_expected_damage,
            expected_damage_percent
        )


    #
    # Evaluate whether there is time to set up.
    #


    threat = get_ai_best_damage_evaluation(
        defender,
        attacker
    )


    incoming_percent = 0.0
    incoming_possible_ko = False
    incoming_guaranteed_ko = False


    if threat is not None:


        threat_evaluation = (
            threat["evaluation"]
        )


        incoming_percent = (
            threat_evaluation.get(
                "expected_percent",
                0.0
            )
        )


        incoming_possible_ko = (
            threat_evaluation.get(
                "possible_ko",
                False
            )
        )


        incoming_guaranteed_ko = (
            threat_evaluation.get(
                "guaranteed_ko",
                False
            )
        )


    #
    # Already focused or unable to benefit:
    # minimum evaluation weight.
    #
    # The action selector will separately exclude
    # an already-active Focus Energy.
    #


    if (
        current_bonus > 0
        or damaging_move_count == 0
        or best_damage_gain <= 0.0
    ):


        setup_score = 0.01


    else:


        #
        # Reward a meaningful future damage improvement.
        # The fixed setup cost prevents small gains from
        # outweighing immediate attacks too easily.
        #


        setup_score = (
            4.0
            + best_damage_gain * 1.5
        )


        if incoming_guaranteed_ko:


            setup_score *= 0.08


        elif incoming_possible_ko:


            setup_score *= 0.35


        elif incoming_percent >= 70.0:


            setup_score *= 0.55


        elif incoming_percent >= 45.0:


            setup_score *= 0.75


        if attacker.hp_max > 0:


            hp_percent = (
                attacker.hp_current
                / attacker.hp_max
                * 100.0
            )


        else:


            hp_percent = 0.0


        if hp_percent <= 10.0:


            setup_score *= 0.25


        elif hp_percent <= 25.0:


            setup_score *= 0.55


        setup_score = max(
            0.01,
            setup_score
        )


    return {
        "kind": "CRITICAL_STAGE",
        "min_percent": 0.0,
        "max_percent": 0.0,
        "average_percent": 0.0,
        "expected_percent": setup_score,
        "accuracy": 100,
        "possible_ko": False,
        "guaranteed_ko": False,
        "weight": setup_score,
        "applied_stages": (
            0 if current_bonus > 0 else 2
        ),
        "critical_stage_active": (
            current_bonus > 0
        ),
        "critical_damage_gain": (
            best_damage_gain
        ),
        "focused_expected_damage": (
            best_expected_damage
        ),
        "damaging_move_count": (
            damaging_move_count
        )
    }

def get_ai_damage_move_stat_effect_score(
    attacker,
    defender,
    move,
    minimum_roll_ko
):

    try:

        effectiveness = (
            combined_effectiveness(
                move.type,
                defender.species.types
            )
        )

    except (
        AttributeError,
        TypeError,
        ValueError
    ):

        effectiveness = 1.0

    if effectiveness == 0.0:

        return {
            "score": 0.0,
            "expected_stages": 0.0,
            "stat_stage_score": 0.0,
            "paralysis_score": 0.0,
            "poison_score": 0.0,
            "bad_poison_score": 0.0,
            "burn_score": 0.0,
            "sleep_score": 0.0,
            "freeze_score": 0.0,
            "paralysis_evaluation": {
                "score": 0.0,
                "eligible": False,
                "reason": "NO_EFFECT"
            },
            "poison_evaluation": {
                "score": 0.0,
                "eligible": False,
                "reason": "NO_EFFECT"
            },
            "bad_poison_evaluation": {
                "score": 0.0,
                "eligible": False,
                "reason": "NO_EFFECT"
            },
            "burn_evaluation": {
                "score": 0.0,
                "eligible": False,
                "reason": "NO_EFFECT"
            },
            "sleep_evaluation": {
                "score": 0.0,
                "eligible": False,
                "reason": "NO_EFFECT"
            },
            "freeze_evaluation": {
                "score": 0.0,
                "eligible": False,
                "reason": "NO_EFFECT"
            }
        }

    stat_stage_evaluation = (
        get_ai_stat_stage_effect_score(
            attacker=attacker,
            defender=defender,
            move=move,
            minimum_roll_ko=(
                minimum_roll_ko
            )
        )
    )

    paralysis_evaluation = (
        get_ai_paralysis_effect_evaluation(
            attacker=attacker,
            defender=defender,
            move=move,
            minimum_roll_ko=(
                minimum_roll_ko
            )
        )
    )

    poison_evaluation = (
        get_ai_poison_effect_evaluation(
            attacker=attacker,
            defender=defender,
            move=move,
            minimum_roll_ko=(
                minimum_roll_ko
            )
        )
    )

    bad_poison_evaluation = (
        get_ai_bad_poison_effect_evaluation(
            attacker=attacker,
            defender=defender,
            move=move,
            minimum_roll_ko=(
                minimum_roll_ko
            )
        )
    )

    burn_evaluation = (
        get_ai_burn_effect_evaluation(
            attacker=attacker,
            defender=defender,
            move=move,
            minimum_roll_ko=(
                minimum_roll_ko
            )
        )
    )

    sleep_evaluation = (
        get_ai_sleep_effect_evaluation(
            attacker=attacker,
            defender=defender,
            move=move,
            minimum_roll_ko=(
                minimum_roll_ko
            )
        )
    )

    freeze_evaluation = (
        get_ai_freeze_effect_evaluation(
            attacker=attacker,
            defender=defender,
            move=move,
            minimum_roll_ko=(
                minimum_roll_ko
            )
        )
    )

    stat_stage_score = (
        stat_stage_evaluation[
            "score"
        ]
    )

    paralysis_score = (
        paralysis_evaluation[
            "score"
        ]
    )

    poison_score = (
        poison_evaluation[
            "score"
        ]
    )

    bad_poison_score = (
        bad_poison_evaluation[
            "score"
        ]
    )

    burn_score = (
        burn_evaluation[
            "score"
        ]
    )

    sleep_score = (
        sleep_evaluation[
            "score"
        ]
    )

    freeze_score = (
        freeze_evaluation[
            "score"
        ]
    )

    total_score = (
        stat_stage_score
        + paralysis_score
        + poison_score
        + bad_poison_score
        + burn_score
        + sleep_score
        + freeze_score
    )

    return {
        "score": total_score,
        "expected_stages": (
            stat_stage_evaluation[
                "expected_stages"
            ]
        ),
        "stat_stage_score": (
            stat_stage_score
        ),
        "paralysis_score": (
            paralysis_score
        ),
        "poison_score": (
            poison_score
        ),
        "bad_poison_score": (
            bad_poison_score
        ),
        "burn_score": (
            burn_score
        ),
        "sleep_score": (
            sleep_score
        ),
        "freeze_score": (
            freeze_score
        ),
        "paralysis_evaluation": (
            paralysis_evaluation
        ),
        "poison_evaluation": (
            poison_evaluation
        ),
        "bad_poison_evaluation": (
            bad_poison_evaluation
        ),
        "burn_evaluation": (
            burn_evaluation
        ),
        "sleep_evaluation": (
            sleep_evaluation
        ),
        "freeze_evaluation": (
            freeze_evaluation
        )
    }

def apply_ai_status_move_context_penalties(
    attacker,
    defender,
    score
):

    score = max(
        0.0,
        float(
            score
        )
    )

    player_threat = (
        get_ai_best_damage_evaluation(
            defender,
            attacker
        )
    )

    if player_threat is None:

        incoming_percent = 0.0
        incoming_possible_ko = False
        incoming_guaranteed_ko = False

    else:

        incoming_evaluation = (
            player_threat[
                "evaluation"
            ]
        )

        incoming_percent = (
            incoming_evaluation.get(
                "expected_percent",
                0.0
            )
        )

        incoming_possible_ko = bool(
            incoming_evaluation.get(
                "possible_ko",
                False
            )
        )

        incoming_guaranteed_ko = bool(
            incoming_evaluation.get(
                "guaranteed_ko",
                False
            )
        )

    immediate_damage = (
        get_ai_best_damage_evaluation(
            attacker,
            defender
        )
    )

    if immediate_damage is None:

        immediate_possible_ko = False
        immediate_guaranteed_ko = False

    else:

        immediate_evaluation = (
            immediate_damage[
                "evaluation"
            ]
        )

        immediate_possible_ko = bool(
            immediate_evaluation.get(
                "possible_ko",
                False
            )
        )

        immediate_guaranteed_ko = bool(
            immediate_evaluation.get(
                "guaranteed_ko",
                False
            )
        )

    if incoming_guaranteed_ko:

        score *= 0.08

    elif incoming_possible_ko:

        score *= 0.35

    elif incoming_percent >= 70.0:

        score *= 0.55

    elif incoming_percent >= 45.0:

        score *= 0.75

    if immediate_guaranteed_ko:

        score *= 0.08

    elif immediate_possible_ko:

        score *= 0.35

    if attacker.hp_max <= 0:

        attacker_hp_percent = 0.0

    else:

        attacker_hp_percent = (
            attacker.hp_current
            / attacker.hp_max
            * 100
        )

    if attacker_hp_percent <= 10.0:

        score *= 0.25

    elif attacker_hp_percent <= 25.0:

        score *= 0.55

    return max(
        0.01,
        score
    )

def get_ai_sleep_effect_evaluation(
    attacker,
    defender,
    move,
    minimum_roll_ko=False
):

    result = {
        "score": 0.0,
        "base_value": 0.0,
        "threat_value": 0.0,
        "effect_chance": 0,
        "eligible": False,
        "reason": "NO_SLEEP_EFFECT"
    }

    if (
        attacker is None
        or
        defender is None
        or
        move is None
    ):

        result[
            "reason"
        ] = "INVALID"

        return result

    effects = getattr(
        move,
        "effects",
        []
    )

    if not isinstance(
        effects,
        list
    ):

        return result

    sleep_effects = []

    for effect in effects:

        if not isinstance(
            effect,
            dict
        ):

            continue

        effect_type = str(
            effect.get(
                "effect",
                ""
            )
        ).strip().upper()

        requested_status = (
            normalize_ai_status(
                effect.get(
                    "status"
                )
            )
        )

        effect_target = str(
            effect.get(
                "target",
                ""
            )
        ).strip().upper()

        if (
            effect_type
            != "STATUS"
            or
            requested_status
            != "SLEEP"
            or
            effect_target
            != "OPPONENT"
        ):

            continue

        sleep_effects.append(
            effect
        )

    if len(
        sleep_effects
    ) == 0:

        return result

    #
    # An opponent-targeted sleep effect cannot matter when the
    # damaging move's minimum roll already knocks out the target.
    #

    if minimum_roll_ko:

        result[
            "reason"
        ] = "TARGET_KO"

        return result

    defender_status = (
        normalize_ai_status(
            getattr(
                defender,
                "status",
                None
            )
        )
    )

    if defender_status is not None:

        result[
            "reason"
        ] = "ALREADY_STATUS"

        return result

    try:

        defender_types = {
            str(
                type_name
            ).strip().upper()
            for type_name
            in defender.species.types
        }

    except (
        AttributeError,
        TypeError
    ):

        defender_types = set()

    eligible_effects = []

    for effect in sleep_effects:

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
            in defender_types
        ):

            continue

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

        blocked_target_types = {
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

        if len(
            defender_types.intersection(
                blocked_target_types
            )
        ) > 0:

            continue

        eligible_effects.append(
            effect
        )

    if len(
        eligible_effects
    ) == 0:

        result[
            "reason"
        ] = "MOVE_IMMUNITY"

        return result

    if defender.hp_max <= 0:

        defender_hp_percent = 0.0

    else:

        defender_hp_percent = (
            defender.hp_current
            / defender.hp_max
            * 100
        )

    #
    # Sleep lasts 1-3 skipped actions, with an average duration of
    # two actions.
    #
    # Give sleep a baseline value, then add value based on the
    # target's strongest expected attack against the AI Pokemon.
    #

    if defender_hp_percent > 50.0:

        duration_value = 18.0

    elif defender_hp_percent > 25.0:

        duration_value = 12.0

    elif defender_hp_percent > 12.5:

        duration_value = 6.0

    else:

        duration_value = 2.0

    defender_threat = (
        get_ai_best_damage_evaluation(
            defender,
            attacker,
            damage_only=True
        )
    )

    if defender_threat is None:

        threat_percent = 0.0

    else:

        try:

            threat_percent = float(
                defender_threat[
                    "evaluation"
                ].get(
                    "expected_percent",
                    0.0
                )
            )

        except (
            KeyError,
            TypeError,
            ValueError
        ):

            threat_percent = 0.0

    #
    # Preventing two expected actions can be extremely valuable,
    # particularly against a dangerous attacker.
    #
    # Cap this contribution so sleep does not overwhelm every other
    # strategy.
    #

    threat_value = min(
        32.0,
        threat_percent
        * 0.65
    )

    base_value = (
        duration_value
        + threat_value
    )

    effect_groups = {}

    for effect in eligible_effects:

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

    total_score = 0.0
    highest_effect_chance = 0

    for grouped_effects in effect_groups.values():

        if len(
            grouped_effects
        ) == 0:

            continue

        try:

            effect_chance = int(
                grouped_effects[
                    0
                ].get(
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

        highest_effect_chance = max(
            highest_effect_chance,
            effect_chance
        )

        total_score += (
            base_value
            * effect_chance
            / 100
        )

    result[
        "score"
    ] = total_score

    result[
        "base_value"
    ] = base_value

    result[
        "threat_value"
    ] = threat_value

    result[
        "effect_chance"
    ] = highest_effect_chance

    result[
        "eligible"
    ] = True

    result[
        "reason"
    ] = None

    return result

def get_ai_status_move_evaluation(
    attacker,
    defender,
    move
):

    effects = getattr(
        move,
        "effects",
        []
    )


    if isinstance(
        effects,
        list
    ):


        for effect in effects:


            if not isinstance(
                effect,
                dict
            ):


                continue


            if (
                str(
                    effect.get(
                        "effect",
                        ""
                    )
                ).upper()
                == "CRITICAL_STAGE"
            ):


                return (
                    get_ai_critical_stage_move_evaluation(
                        attacker,
                        defender,
                        move
                    )
                )

    base_evaluation = (
        get_ai_stat_move_evaluation(
            attacker,
            defender,
            move
        )
    )

    poison_evaluation = (
        get_ai_poison_effect_evaluation(
            attacker=attacker,
            defender=defender,
            move=move,
            minimum_roll_ko=False
        )
    )

    bad_poison_evaluation = (
        get_ai_bad_poison_effect_evaluation(
            attacker=attacker,
            defender=defender,
            move=move,
            minimum_roll_ko=False
        )
    )

    burn_evaluation = (
        get_ai_burn_effect_evaluation(
            attacker=attacker,
            defender=defender,
            move=move,
            minimum_roll_ko=False
        )
    )

    sleep_evaluation = (
        get_ai_sleep_effect_evaluation(
            attacker=attacker,
            defender=defender,
            move=move,
            minimum_roll_ko=False
        )
    )

    freeze_evaluation = (
        get_ai_freeze_effect_evaluation(
            attacker=attacker,
            defender=defender,
            move=move,
            minimum_roll_ko=False
        )
    )

    poison_score = (
        poison_evaluation[
            "score"
        ]
    )

    bad_poison_score = (
        bad_poison_evaluation[
            "score"
        ]
    )

    burn_score = (
        burn_evaluation[
            "score"
        ]
    )

    sleep_score = (
        sleep_evaluation[
            "score"
        ]
    )

    freeze_score = (
        freeze_evaluation[
            "score"
        ]
    )

    status_effect_score = (
        poison_score
        + bad_poison_score
        + burn_score
        + sleep_score
        + freeze_score
    )

    if status_effect_score <= 0.0:

        result = dict(
            base_evaluation
        )

        result[
            "poison_score"
        ] = 0.0

        result[
            "bad_poison_score"
        ] = 0.0

        result[
            "burn_score"
        ] = 0.0

        result[
            "sleep_score"
        ] = 0.0

        result[
            "freeze_score"
        ] = 0.0

        result[
            "poison_evaluation"
        ] = poison_evaluation

        result[
            "bad_poison_evaluation"
        ] = bad_poison_evaluation

        result[
            "burn_evaluation"
        ] = burn_evaluation

        result[
            "sleep_evaluation"
        ] = sleep_evaluation

        result[
            "freeze_evaluation"
        ] = freeze_evaluation

        return result

    try:

        existing_weight = float(
            base_evaluation.get(
                "weight",
                0.01
            )
        )

    except (
        TypeError,
        ValueError
    ):

        existing_weight = 0.01

    existing_has_value = (
        existing_weight
        > 0.011
    )

    move_accuracy = (
        get_ai_move_accuracy(
            attacker,
            defender,
            move
        )
    )

    status_accuracy_score = (
        status_effect_score
        * move_accuracy
        / 100
    )

    if existing_has_value:

        combined_score = (
            existing_weight
            + status_accuracy_score
        )

    else:

        combined_score = (
            apply_ai_status_move_context_penalties(
                attacker=attacker,
                defender=defender,
                score=(
                    status_accuracy_score
                )
            )
        )

    combined_score = max(
        0.01,
        combined_score
    )

    result = dict(
        base_evaluation
    )

    result[
        "kind"
    ] = "STAT"

    result[
        "expected_percent"
    ] = combined_score

    result[
        "accuracy"
    ] = move_accuracy

    result[
        "weight"
    ] = combined_score

    result[
        "poison_score"
    ] = poison_score

    result[
        "bad_poison_score"
    ] = bad_poison_score

    result[
        "burn_score"
    ] = burn_score

    result[
        "sleep_score"
    ] = sleep_score

    result[
        "freeze_score"
    ] = freeze_score

    result[
        "status_accuracy_score"
    ] = status_accuracy_score

    result[
        "poison_evaluation"
    ] = poison_evaluation

    result[
        "bad_poison_evaluation"
    ] = bad_poison_evaluation

    result[
        "burn_evaluation"
    ] = burn_evaluation

    result[
        "sleep_evaluation"
    ] = sleep_evaluation

    result[
        "freeze_evaluation"
    ] = freeze_evaluation

    return result

def get_ai_freeze_effect_evaluation(
    attacker,
    defender,
    move,
    minimum_roll_ko=False
):

    result = {
        "score": 0.0,
        "base_value": 0.0,
        "threat_value": 0.0,
        "effect_chance": 0,
        "eligible": False,
        "reason": "NO_FREEZE_EFFECT"
    }

    if (
        attacker is None
        or
        defender is None
        or
        move is None
    ):

        result[
            "reason"
        ] = "INVALID"

        return result

    effects = getattr(
        move,
        "effects",
        []
    )

    if not isinstance(
        effects,
        list
    ):

        return result

    freeze_effects = []

    for effect in effects:

        if not isinstance(
            effect,
            dict
        ):

            continue

        effect_type = str(
            effect.get(
                "effect",
                ""
            )
        ).strip().upper()

        requested_status = (
            normalize_ai_status(
                effect.get(
                    "status"
                )
            )
        )

        effect_target = str(
            effect.get(
                "target",
                ""
            )
        ).strip().upper()

        if (
            effect_type
            != "STATUS"
            or
            requested_status
            != "FREEZE"
            or
            effect_target
            != "OPPONENT"
        ):

            continue

        freeze_effects.append(
            effect
        )

    if len(
        freeze_effects
    ) == 0:

        return result

    #
    # The freeze effect does not matter if the damaging move's
    # minimum roll already knocks out the target.
    #

    if minimum_roll_ko:

        result[
            "reason"
        ] = "TARGET_KO"

        return result

    defender_status = (
        normalize_ai_status(
            getattr(
                defender,
                "status",
                None
            )
        )
    )

    if defender_status is not None:

        result[
            "reason"
        ] = "ALREADY_STATUS"

        return result

    try:

        defender_types = {
            str(
                type_name
            ).strip().upper()
            for type_name
            in defender.species.types
        }

    except (
        AttributeError,
        TypeError
    ):

        defender_types = set()

    #
    # Ice-type Pokemon cannot receive freeze.
    #

    if "ICE" in defender_types:

        result[
            "reason"
        ] = "ICE_IMMUNE"

        return result

    eligible_effects = []

    for effect in freeze_effects:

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

        blocked_target_types = {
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

        if len(
            defender_types.intersection(
                blocked_target_types
            )
        ) > 0:

            continue

        eligible_effects.append(
            effect
        )

    if len(
        eligible_effects
    ) == 0:

        result[
            "reason"
        ] = "MOVE_IMMUNITY"

        return result

    if defender.hp_max <= 0:

        defender_hp_percent = 0.0

    else:

        defender_hp_percent = (
            defender.hp_current
            / defender.hp_max
            * 100
        )

    #
    # Freeze has an 80% chance to prevent the target's next
    # attempted action.
    #
    # Its baseline value falls when the target is close to
    # fainting because immediate damage becomes more useful.
    #

    if defender_hp_percent > 50.0:

        duration_value = 20.0

    elif defender_hp_percent > 25.0:

        duration_value = 13.0

    elif defender_hp_percent > 12.5:

        duration_value = 6.0

    else:

        duration_value = 2.0

    defender_threat = (
        get_ai_best_damage_evaluation(
            defender,
            attacker,
            damage_only=True
        )
    )

    if defender_threat is None:

        threat_percent = 0.0

    else:

        try:

            threat_percent = float(
                defender_threat[
                    "evaluation"
                ].get(
                    "expected_percent",
                    0.0
                )
            )

        except (
            KeyError,
            TypeError,
            ValueError
        ):

            threat_percent = 0.0

    #
    # The frozen target has an 80% chance of losing its next
    # action. Cap the contribution so freeze does not overwhelm
    # the move's ordinary damage evaluation.
    #

    threat_value = min(
        32.0,
        threat_percent
        * 0.80
    )

    base_value = (
        duration_value
        + threat_value
    )

    effect_groups = {}

    for effect in eligible_effects:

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

    total_score = 0.0
    highest_effect_chance = 0

    for grouped_effects in effect_groups.values():

        if len(
            grouped_effects
        ) == 0:

            continue

        try:

            effect_chance = int(
                grouped_effects[
                    0
                ].get(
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

        highest_effect_chance = max(
            highest_effect_chance,
            effect_chance
        )

        total_score += (
            base_value
            * effect_chance
            / 100
        )

    result[
        "score"
    ] = total_score

    result[
        "base_value"
    ] = base_value

    result[
        "threat_value"
    ] = threat_value

    result[
        "effect_chance"
    ] = highest_effect_chance

    result[
        "eligible"
    ] = True

    result[
        "reason"
    ] = None

    return result

def get_ai_bad_poison_effect_evaluation(
    attacker,
    defender,
    move,
    minimum_roll_ko=False
):

    result = {
        "score": 0.0,
        "base_value": 0.0,
        "effect_chance": 0,
        "eligible": False,
        "reason": "NO_BAD_POISON_EFFECT"
    }

    if (
        attacker is None
        or
        defender is None
        or
        move is None
    ):

        result[
            "reason"
        ] = "INVALID"

        return result

    effects = getattr(
        move,
        "effects",
        []
    )

    if not isinstance(
        effects,
        list
    ):

        return result

    bad_poison_effects = []

    for effect in effects:

        if not isinstance(
            effect,
            dict
        ):

            continue

        effect_type = str(
            effect.get(
                "effect",
                ""
            )
        ).strip().upper()

        requested_status = (
            normalize_ai_status(
                effect.get(
                    "status"
                )
            )
        )

        effect_target = str(
            effect.get(
                "target",
                ""
            )
        ).strip().upper()

        if (
            effect_type
            != "STATUS"
            or
            requested_status
            != "BAD_POISON"
            or
            effect_target
            != "OPPONENT"
        ):

            continue

        bad_poison_effects.append(
            effect
        )

    if len(
        bad_poison_effects
    ) == 0:

        return result

    #
    # An opponent-targeted bad-poison effect does not occur when
    # the damaging move's minimum roll already knocks out the
    # target.
    #

    if minimum_roll_ko:

        result[
            "reason"
        ] = "TARGET_KO"

        return result

    defender_status = (
        normalize_ai_status(
            getattr(
                defender,
                "status",
                None
            )
        )
    )

    if defender_status is not None:

        result[
            "reason"
        ] = "ALREADY_STATUS"

        return result

    try:

        defender_types = {
            str(
                type_name
            ).strip().upper()
            for type_name
            in defender.species.types
        }

    except (
        AttributeError,
        TypeError
    ):

        defender_types = set()

    #
    # Poison- and Steel-type Pokemon cannot receive bad poison.
    #

    if "POISON" in defender_types:

        result[
            "reason"
        ] = "POISON_IMMUNE"

        return result

    if "STEEL" in defender_types:

        result[
            "reason"
        ] = "STEEL_IMMUNE"

        return result

    eligible_effects = []

    for effect in bad_poison_effects:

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
            in defender_types
        ):

            continue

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

        blocked_target_types = {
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

        if len(
            defender_types.intersection(
                blocked_target_types
            )
        ) > 0:

            continue

        eligible_effects.append(
            effect
        )

    if len(
        eligible_effects
    ) == 0:

        result[
            "reason"
        ] = "MOVE_IMMUNITY"

        return result

    if defender.hp_max <= 0:

        defender_hp_percent = 0.0

    else:

        defender_hp_percent = (
            defender.hp_current
            / defender.hp_max
            * 100
        )

    #
    # Bad poison deals:
    #
    #     First tick:   1/16 maximum HP
    #     Second tick:  2/16 maximum HP
    #     Third tick:   3/16 maximum HP
    #
    # Three uninterrupted ticks total 6/16, or 37.5% maximum HP.
    #
    # The AI values that long-term pressure most highly against a
    # healthy target. The value falls sharply when direct damage is
    # likely to finish the target before bad poison escalates.
    #

    if defender_hp_percent > 75.0:

        base_value = 37.5

    elif defender_hp_percent > 50.0:

        base_value = 30.0

    elif defender_hp_percent > 25.0:

        base_value = 18.0

    elif defender_hp_percent > 12.5:

        base_value = 8.0

    else:

        base_value = 3.0

    effect_groups = {}

    for effect in eligible_effects:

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

    total_score = 0.0
    highest_effect_chance = 0

    for grouped_effects in effect_groups.values():

        if len(
            grouped_effects
        ) == 0:

            continue

        try:

            effect_chance = int(
                grouped_effects[
                    0
                ].get(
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

        highest_effect_chance = max(
            highest_effect_chance,
            effect_chance
        )

        total_score += (
            base_value
            * effect_chance
            / 100
        )

    result[
        "score"
    ] = total_score

    result[
        "base_value"
    ] = base_value

    result[
        "effect_chance"
    ] = highest_effect_chance

    result[
        "eligible"
    ] = True

    result[
        "reason"
    ] = None

    return result

def heal_battle_team(
    team
):

    if team is None:
        return

    for pokemon in team:

        if pokemon is None:
            continue

        #
        # Restore HP.
        #

        pokemon.hp_current = (
            pokemon.hp_max
        )

        #
        # Cure persistent status conditions.
        #

        pokemon.status = None

        #
        # Reset status-related counters.
        #

        pokemon.bad_poison_counter = 0

        #
        # Clear temporary battle modifiers.
        #

        pokemon.reset_stat_modifiers()

def reset_battle_revealed_information():

    app.BATTLE_revealed_opponent_indices = (
        set()
    )

    app.BATTLE_revealed_opponent_moves = {}


def reveal_battle_opponent_pokemon(
    pokemon_index
):

    opponent_team = (
        app.opponent_team
        or []
    )

    try:

        pokemon_index = int(
            pokemon_index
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
            opponent_team
        )
    ):

        return False

    app.BATTLE_revealed_opponent_indices.add(
        pokemon_index
    )

    if (
        pokemon_index
        not in app.BATTLE_revealed_opponent_moves
    ):

        app.BATTLE_revealed_opponent_moves[
            pokemon_index
        ] = set()

    return True


def reveal_battle_opponent_move(
    pokemon_index,
    move_index
):

    opponent_team = (
        app.opponent_team
        or []
    )

    try:

        pokemon_index = int(
            pokemon_index
        )

        move_index = int(
            move_index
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
            opponent_team
        )
    ):

        return False

    pokemon = (
        opponent_team[
            pokemon_index
        ]
    )

    if not (
        0
        <= move_index
        < len(
            pokemon.moves
        )
    ):

        return False

    reveal_battle_opponent_pokemon(
        pokemon_index
    )

    app.BATTLE_revealed_opponent_moves[
        pokemon_index
    ].add(
        move_index
    )

    return True


def is_battle_opponent_pokemon_revealed(
    pokemon_index
):

    if app.option_omniscient:

        return True

    try:

        pokemon_index = int(
            pokemon_index
        )

    except (
        TypeError,
        ValueError
    ):

        return False

    return (
        pokemon_index
        in app.BATTLE_revealed_opponent_indices
    )


def get_revealed_battle_opponent_copy(
    pokemon_index
):

    opponent_team = (
        app.opponent_team
        or []
    )

    try:

        pokemon_index = int(
            pokemon_index
        )

    except (
        TypeError,
        ValueError
    ):

        return None

    if not (
        0
        <= pokemon_index
        < len(
            opponent_team
        )
    ):

        return None

    if not (
        is_battle_opponent_pokemon_revealed(
            pokemon_index
        )
    ):

        return None

    source_pokemon = (
        opponent_team[
            pokemon_index
        ]
    )

    try:

        pokemon_data = (
            source_pokemon.to_dict()
        )

        pokemon_copy = (
            source_pokemon.__class__.from_dict(
                pokemon_data
            )
        )

    except (
        AttributeError,
        KeyError,
        TypeError,
        ValueError
    ):

        return None

    if app.option_omniscient:

        return pokemon_copy

    revealed_move_indices = (
        app.BATTLE_revealed_opponent_moves.get(
            pokemon_index,
            set()
        )
    )

    pokemon_copy.moves = [
        move
        for move_index, move
        in enumerate(
            pokemon_copy.moves
        )
        if (
            move_index
            in revealed_move_indices
        )
    ]

    return pokemon_copy

def evaluate_ai_switch_candidate(
    candidate,
    player_pokemon
):

    candidate_attack = (
        get_ai_best_damage_evaluation(
            candidate,
            player_pokemon
        )
    )

    player_attack = (
        get_ai_best_damage_evaluation(
            player_pokemon,
            candidate
        )
    )

    if candidate_attack is None:

        candidate_damage = 0.0

    else:

        candidate_damage = (
            candidate_attack[
                "evaluation"
            ][
                "expected_percent"
            ]
        )

    if player_attack is None:

        incoming_damage = 0.0

    else:

        incoming_damage = (
            player_attack[
                "evaluation"
            ][
                "expected_percent"
            ]
        )

    if candidate.hp_max <= 0:

        remaining_hp_percent = 0.0

    else:

        remaining_hp_percent = (
            candidate.hp_current
            / candidate.hp_max
            * 100
        )

    survival_margin = max(
        0.0,
        remaining_hp_percent
        - incoming_damage
    )

    speed_bonus = 0.0

    if (
        candidate.speed
        >
        player_pokemon.speed
    ):

        speed_bonus = 12.0

    score = (
        candidate_damage
        + survival_margin
        * 0.45
        + remaining_hp_percent
        * 0.15
        + speed_bonus
    )

    if (
        player_attack is not None
        and
        player_attack[
            "evaluation"
        ][
            "guaranteed_ko"
        ]
    ):

        score *= 0.35

    elif (
        player_attack is not None
        and
        player_attack[
            "evaluation"
        ][
            "possible_ko"
        ]
    ):

        score *= 0.65

    return max(
        0.1,
        score
    )

def get_battle_replacement_indices(
    side
):

    team = (
        get_battle_side_team(
            side
        )
    )

    replacement_indices = []

    for pokemon_index, pokemon in enumerate(
        team
    ):

        if pokemon.is_fainted():

            continue

        replacement_indices.append(
            pokemon_index
        )

    return replacement_indices

def get_battle_side_active_pokemon(
    side
):

    if (
        side
        == TEXT_BATTLE_SIDE_0
    ):

        team = (
            app.player_team
            or []
        )

        lead_index = (
            app.player_lead
        )

    elif (
        side
        == TEXT_BATTLE_SIDE_1
    ):

        team = (
            app.opponent_team
            or []
        )

        lead_index = (
            app.opponent_lead
        )

    else:

        return None

    if lead_index is None:

        lead_index = 0

    if not (
        0
        <= lead_index
        < len(
            team
        )
    ):

        return None

    return (
        team[
            lead_index
        ]
    )

def normalize_battle_action(
    side,
    action
):

    if not isinstance(
        action,
        dict
    ):

        return None

    action_type = (
        action.get(
            "type"
        )
    )

    if action_type == "MOVE":

        try:

            pokemon_index = int(
                action.get(
                    "pokemon_index"
                )
            )

            move_index = int(
                action.get(
                    "move_index"
                )
            )

        except (
            TypeError,
            ValueError
        ):

            return None

        if (
            side
            == TEXT_BATTLE_SIDE_0
        ):

            team = (
                app.player_team
                or []
            )

        else:

            team = (
                app.opponent_team
                or []
            )

        if not (
            0
            <= pokemon_index
            < len(
                team
            )
        ):

            return None

        pokemon = (
            team[
                pokemon_index
            ]
        )

        if not (
            0
            <= move_index
            < len(
                pokemon.moves
            )
        ):

            return None

        return {
            "type": "MOVE",
            "pokemon_index": pokemon_index,
            "move_index": move_index
        }

    if action_type == "SWITCH":

        try:

            pokemon_index = int(
                action.get(
                    "pokemon_index"
                )
            )

        except (
            TypeError,
            ValueError
        ):

            return None

        if (
            side
            == TEXT_BATTLE_SIDE_0
        ):

            team = (
                app.player_team
                or []
            )

            active_index = (
                app.player_lead
            )

        else:

            team = (
                app.opponent_team
                or []
            )

            active_index = (
                app.opponent_lead
            )

        if not (
            0
            <= pokemon_index
            < len(
                team
            )
        ):

            return None

        selected_pokemon = (
            team[
                pokemon_index
            ]
        )

        if (
            pokemon_index
            == active_index
            or
            selected_pokemon.is_fainted()
        ):

            return None

        return {
            "type": "SWITCH",
            "pokemon_index": pokemon_index
        }

    return None


def get_battle_action_order_speed(
    side
):

    pokemon = (
        get_battle_side_active_pokemon(
            side
        )
    )

    if pokemon is None:

        return 0

    try:

        return (
            pokemon.get_effective_stat(
                "SPE"
            )
        )

    except (
        AttributeError,
        TypeError,
        ValueError
    ):

        return (
            pokemon.speed
        )

def reset_battle_side_active_stat_modifiers(
    side
):

    pokemon = (
        get_battle_side_active_pokemon(
            side
        )
    )

    if pokemon is None:

        return

    try:

        pokemon.reset_stat_modifiers()

    except AttributeError:

        pokemon.attack_modifier = 0
        pokemon.defense_modifier = 0
        pokemon.special_attack_modifier = 0
        pokemon.special_defense_modifier = 0
        pokemon.speed_modifier = 0

        pokemon.accuracy_modifier = 0
        pokemon.evasion_modifier = 0

        pokemon.critical_stage_modifier = 0

def get_battle_action_priority(
    side,
    action
):

    if not isinstance(
        action,
        dict
    ):

        return 0

    if (
        action.get(
            "type"
        )
        != "MOVE"
    ):

        return 0

    try:

        pokemon_index = int(
            action.get(
                "pokemon_index"
            )
        )

        move_index = int(
            action.get(
                "move_index"
            )
        )

    except (
        TypeError,
        ValueError
    ):

        return 0

    if (
        side
        == TEXT_BATTLE_SIDE_0
    ):

        team = (
            app.player_team
            or []
        )

    elif (
        side
        == TEXT_BATTLE_SIDE_1
    ):

        team = (
            app.opponent_team
            or []
        )

    else:

        return 0

    if not (
        0
        <= pokemon_index
        < len(
            team
        )
    ):

        return 0

    pokemon = (
        team[
            pokemon_index
        ]
    )

    if not (
        0
        <= move_index
        < len(
            pokemon.moves
        )
    ):

        return 0

    move = (
        pokemon.moves[
            move_index
        ]
    )

    try:

        return int(
            move.priority
        )

    except (
        AttributeError,
        TypeError,
        ValueError
    ):

        return 0

def order_battle_turn_actions(
    side_0_action,
    side_1_action
):

    actions = [
        {
            "side": (
                TEXT_BATTLE_SIDE_0
            ),
            "action": (
                side_0_action
            )
        },
        {
            "side": (
                TEXT_BATTLE_SIDE_1
            ),
            "action": (
                side_1_action
            )
        }
    ]

    side_0_is_switch = (
        side_0_action[
            "type"
        ]
        == "SWITCH"
    )

    side_1_is_switch = (
        side_1_action[
            "type"
        ]
        == "SWITCH"
    )

    #
    # A voluntary switch occurs before an attack.
    #

    if (
        side_0_is_switch
        and
        not side_1_is_switch
    ):

        return [
            actions[
                0
            ],
            actions[
                1
            ]
        ]

    if (
        side_1_is_switch
        and
        not side_0_is_switch
    ):

        return [
            actions[
                1
            ],
            actions[
                0
            ]
        ]

    #
    # When both actions are moves, compare move priority before
    # comparing the Pokemon's Speed.
    #

    if (
        not side_0_is_switch
        and
        not side_1_is_switch
    ):

        side_0_priority = (
            get_battle_action_priority(
                TEXT_BATTLE_SIDE_0,
                side_0_action
            )
        )

        side_1_priority = (
            get_battle_action_priority(
                TEXT_BATTLE_SIDE_1,
                side_1_action
            )
        )

        if (
            side_0_priority
            > side_1_priority
        ):

            return [
                actions[
                    0
                ],
                actions[
                    1
                ]
            ]

        if (
            side_1_priority
            > side_0_priority
        ):

            return [
                actions[
                    1
                ],
                actions[
                    0
                ]
            ]

    #
    # Equal-priority moves and two simultaneous switches use
    # Speed. An exact tie is randomized once by the authority.
    #

    side_0_speed = (
        get_battle_action_order_speed(
            TEXT_BATTLE_SIDE_0
        )
    )

    side_1_speed = (
        get_battle_action_order_speed(
            TEXT_BATTLE_SIDE_1
        )
    )

    if (
        side_0_speed
        > side_1_speed
    ):

        return [
            actions[
                0
            ],
            actions[
                1
            ]
        ]

    if (
        side_1_speed
        > side_0_speed
    ):

        return [
            actions[
                1
            ],
            actions[
                0
            ]
        ]

    random.shuffle(
        actions
    )

    return actions

def build_battle_turn_resolution(
    side_0_action,
    side_1_action
):

    normalized_side_0_action = (
        normalize_battle_action(
            TEXT_BATTLE_SIDE_0,
            side_0_action
        )
    )

    normalized_side_1_action = (
        normalize_battle_action(
            TEXT_BATTLE_SIDE_1,
            side_1_action
        )
    )

    if (
        normalized_side_0_action
        is None
        or
        normalized_side_1_action
        is None
    ):

        return None

    ordered_actions = (
        order_battle_turn_actions(
            normalized_side_0_action,
            normalized_side_1_action
        )
    )

    return {
        "version": 1,
        "actions": {
            TEXT_BATTLE_SIDE_0: (
                normalized_side_0_action
            ),
            TEXT_BATTLE_SIDE_1: (
                normalized_side_1_action
            )
        },
        "ordered_actions": (
            ordered_actions
        ),
        "events": [],
        "battle_result": None,
        "complete": False
    }

def get_active_player_pokemon():

    player_team = (
        app.player_team
        or []
    )

    player_lead = (
        app.player_lead
    )

    if player_lead is None:

        player_lead = 0

    if not (
        0
        <= player_lead
        < len(
            player_team
        )
    ):

        return None

    return (
        player_team[
            player_lead
        ]
    )

def get_active_opponent_pokemon():

    opponent_team = (
        app.opponent_team
        or []
    )

    opponent_lead = (
        app.opponent_lead
    )

    if opponent_lead is None:

        opponent_lead = 0

    if not (
        0
        <= opponent_lead
        < len(
            opponent_team
        )
    ):

        return None

    return (
        opponent_team[
            opponent_lead
        ]
    )

def battle_side_has_available_pokemon(
    side
):

    team = (
        get_battle_side_team(
            side
        )
    )

    return any(
        not pokemon.is_fainted()
        for pokemon
        in team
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

def get_selected_battle_trainer():

    trainer = (
        app.selected_trainer_data
    )

    if isinstance(
        trainer,
        dict
    ):

        return trainer

    return None


def get_battle_opponent_profile():

    if (
        app.connection_socket
        is not None
    ):

        opponent_name = (
            app.opponent_name
            or
            "OPPONENT"
        )

        opponent_sprite = (
            app.opponent_sprite
        )

        if opponent_sprite is None:

            opponent_sprite = 0

        return (
            opponent_name,
            opponent_sprite
        )

    if (
        app.game_mode
        in (
            "ENDLESS",
            "TOURNAMENT",
            "DEFEND_GYM"
        )
    ):

        trainer = (
            get_selected_battle_trainer()
        )

        if trainer is not None:

            return (
                trainer.get(
                    "name",
                    "TRAINER"
                ),
                trainer.get(
                    "sprite",
                    0
                )
            )

        return (
            "TRAINER",
            0
        )

    if (
        app.single_battle_mode
        == "MY_TEAM"
    ):

        return (
            app.player_name,
            app.player_sprite
        )

    if (
        app.single_battle_mode
        == "TRAINER"
    ):

        trainer = (
            get_selected_battle_trainer()
        )

        if trainer is not None:

            return (
                trainer.get(
                    "name",
                    "TRAINER"
                ),
                trainer.get(
                    "sprite",
                    0
                )
            )

    return (
        "TRAINER",
        0
    )


def is_multiplayer_battle():

    return (
        app.multiplayer_transport
        in (
            "LAN",
            "ONLINE"
        )
    )


def is_battle_authority():

    if not is_multiplayer_battle():

        return True

    return bool(
        app.connection_is_host
    )

def load_trainers():
    filepath = os.path.join(
        TEXT_ROOT,
        "data",
        "trainers.json"
    )
    with open(
        filepath,
        "r",
        encoding="utf-8"
    ) as infile:
        return json.load(
            infile
        )

def play_music(filename):
    music_path = os.path.join(
        TEXT_ROOT,
        "music",
        filename
    )
    pygame.mixer.music.load(
        music_path
    )
    if app.option_music_shuffle:
        pygame.mixer.music.play()
    else:
        pygame.mixer.music.play(-1)
    app.current_music = filename

def play_random_menu_music():
    songs = []
    for filename, data in (
        app.music_data.items()
    ):
        if data["menu"]:
            songs.append(filename)
    if not songs:
        return
    song = random.choice(songs)
    app.current_music_mode = ("MENU")
    play_music(song)

def play_random_battle_music():
    songs = []
    for filename, data in (
        app.music_data.items()
    ):
        if data["battle"]:
            songs.append(filename)
    if not songs:
        return
    app.current_music_mode = ("BATTLE")
    play_music(random.choice(songs))

def stop_music():
    pygame.mixer.music.stop()
    app.current_music = None

KEYBOARD_GRID = [
    ["A","B","C","D","E","F","G"],
    ["H","I","J","K","L","M","N"],
    ["O","P","Q","R","S","T","U"],
    ["V","W","X","Y","Z"],
    ["0","1","2","3","4","5","6","7","8","9"],
    ["SPACE","BACK","DONE"]
]

TRAINER_SHEET = None
TRAINER_CELL_SIZE = 65
TRAINER_SPRITE_SIZE = 64
TRAINER_BORDER_SIZE = 1
TRAINER_ALPHA_KEY = (112,192,160)
def load_trainer_sheet():
    global TRAINER_SHEET
    if TRAINER_SHEET is not None:
        return
    filepath = os.path.join(
        TEXT_ROOT,
        "sprites",
        "trainers.png"
    )
    TRAINER_SHEET = pygame.image.load(
        filepath
    ).convert()
    TRAINER_SHEET.set_colorkey(
        TRAINER_ALPHA_KEY
    )
def get_trainer_sprite(sprite_number):
    load_trainer_sheet()
    column = sprite_number % 10
    row = sprite_number // 10
    x = (column * TRAINER_CELL_SIZE + TRAINER_BORDER_SIZE)
    y = (row * TRAINER_CELL_SIZE + TRAINER_BORDER_SIZE)
    rect = pygame.Rect(
        x,
        y,
        TRAINER_SPRITE_SIZE,
        TRAINER_SPRITE_SIZE
    )
    return TRAINER_SHEET.subsurface(
        rect
    )

TYPE_CHART = {
    "Normal": {
        "Rock": 0.5, "Ghost": 0.0, "Steel": 0.5
    },
    "Fire": {
        "Fire": 0.5, "Water": 0.5, "Grass": 2.0, "Ice": 2.0,
        "Bug": 2.0, "Rock": 0.5, "Dragon": 0.5, "Steel": 2.0
    },
    "Water": {
        "Fire": 2.0, "Water": 0.5, "Grass": 0.5, "Ground": 2.0,
        "Rock": 2.0, "Dragon": 0.5
    },
    "Electric": {
        "Flying": 2.0, "Ground": 0.0, "Water": 2.0, "Grass": 0.5,
        "Electric": 0.5, "Dragon": 0.5
    },
    "Grass": {
        "Flying": 0.5, "Poison": 0.5, "Ground": 2.0, "Rock": 2.0,
        "Bug": 0.5, "Steel": 0.5, "Fire": 0.5, "Water": 2.0,
        "Grass": 0.5, "Dragon": 0.5
    },
    "Ice": {
        "Flying": 2.0, "Ground": 2.0, "Steel": 0.5, "Fire": 0.5,
        "Water": 0.5, "Grass": 2.0, "Ice": 0.5, "Dragon": 2.0
    },
    "Fighting": {
        "Normal": 2.0, "Flying": 0.5, "Poison": 0.5, "Rock": 2.0,
        "Bug": 0.5, "Ghost": 0.0, "Steel": 2.0, "Psychic": 0.5,
        "Ice": 2.0, "Dark": 2.0, "Fairy": 0.5
    },
    "Poison": {
        "Poison": 0.5, "Ground": 0.5, "Rock": 0.5, "Ghost": 0.5,
        "Steel": 0.0, "Grass": 2.0, "Fairy": 2.0
    },
    "Ground": {
        "Flying": 0.0, "Poison": 2.0, "Rock": 2.0, "Bug": 0.5,
        "Steel": 2.0, "Fire": 2.0, "Grass": 0.5, "Electric": 2.0
    },
    "Flying": {
        "Fighting": 2.0, "Rock": 0.5, "Bug": 2.0, "Steel": 0.5,
        "Grass": 2.0, "Electric": 0.5
    },
    "Psychic": {
        "Fighting": 2.0, "Poison": 2.0, "Steel": 0.5, "Psychic": 0.5,
        "Dark": 0.0
    },
    "Bug": {
        "Fighting": 0.5, "Flying": 0.5, "Poison": 0.5, "Ghost": 0.5,
        "Steel": 0.5, "Fire": 0.5, "Grass": 2.0, "Psychic": 2.0,
        "Dark": 2.0, "Fairy": 0.5
    },
    "Rock": {
        "Fighting": 0.5, "Flying": 2.0, "Ground": 0.5, "Bug": 2.0,
        "Steel": 0.5, "Fire": 2.0, "Ice": 2.0
    },
    "Ghost": {
        "Normal": 0.0, "Ghost": 2.0, "Psychic": 2.0, "Dark": 0.5
    },
    "Dragon": {
        "Steel": 0.5, "Dragon": 2.0, "Fairy": 0.0
    },
    "Dark": {
        "Fighting": 0.5, "Ghost": 2.0, "Psychic": 2.0, "Dark": 0.5,
        "Fairy": 0.5
    },
    "Steel": {
        "Rock": 2.0, "Steel": 0.5, "Fire": 0.5, "Water": 0.5,
        "Electric": 0.5, "Ice": 2.0, "Fairy": 2.0
    },
    "Fairy": {
        "Fighting": 2.0, "Poison": 0.5, "Steel": 0.5, "Fire": 0.5,
        "Dragon": 2.0, "Dark": 2.0
    }
}

def type_effectiveness(attack_type: str, defense_type: str) -> float:
    """Return the damage multiplier for attack_type hitting defense_type."""
    return TYPE_CHART.get(attack_type, {}).get(defense_type, 1.0)

def combined_effectiveness(attack_type: str, defender_types: list[str]) -> float:
    multiplier = 1.0
    for t in defender_types:
        multiplier *= type_effectiveness(attack_type, t)
    return multiplier

def defensive_profile(pokemon):
    """Return lists of weaknesses, resistances, and immunities."""
    weaknesses = []
    resistances = []
    immunities = []

    for attack_type in TYPE_CHART.keys():
        mult = 1.0
        for t in pokemon.types:
            mult *= type_effectiveness(attack_type, t)

        if mult == 0:
            immunities.append(attack_type.lower())
        elif mult > 1:
            weaknesses.append(attack_type.lower())
        elif mult < 1:
            resistances.append(attack_type.lower())

    return weaknesses, resistances, immunities
TYPE_ORDER = [
    "Normal",
    "Fire",
    "Water",
    "Grass",
    "Electric",
    "Ice",
    "Fighting",
    "Poison",
    "Ground",
    "Flying",
    "Psychic",
    "Bug",
    "Rock",
    "Ghost",
    "Dragon",
    "Dark",
    "Steel",
    "Fairy"
]
def get_affinities(pokemon):
    affinities = {}
    for attacking_type in TYPE_ORDER:
        multiplier = 1
        for defending_type in pokemon.species.types:
            multiplier *= (
                type_effectiveness(
                    attacking_type,
                    defending_type
                )
            )
        affinities[
            attacking_type
        ] = multiplier
    return affinities

def get_ai_switch_candidate_evaluation(
    candidate,
    player_pokemon
):

    candidate_attack = (
        get_ai_best_damage_evaluation(
            candidate,
            player_pokemon
        )
    )

    player_attack = (
        get_ai_best_damage_evaluation(
            player_pokemon,
            candidate
        )
    )

    if candidate_attack is None:

        candidate_damage = 0.0

    else:

        candidate_damage = (
            candidate_attack[
                "evaluation"
            ].get(
                "expected_percent",
                0.0
            )
        )

    if player_attack is None:

        incoming_expected_percent = 0.0
        incoming_possible_ko = False
        incoming_guaranteed_ko = False
        incoming_minimum_damage = 0
        incoming_estimated_damage = 0
        incoming_maximum_damage = 0

    else:

        incoming_evaluation = (
            player_attack[
                "evaluation"
            ]
        )

        incoming_expected_percent = (
            incoming_evaluation.get(
                "expected_percent",
                0.0
            )
        )

        incoming_possible_ko = (
            incoming_evaluation.get(
                "possible_ko",
                False
            )
        )

        incoming_guaranteed_ko = (
            incoming_evaluation.get(
                "guaranteed_ko",
                False
            )
        )

        incoming_minimum_damage = (
            incoming_evaluation.get(
                "minimum_damage",
                0
            )
        )

        incoming_estimated_damage = (
            incoming_evaluation.get(
                "estimated_damage",
                0
            )
        )

        incoming_maximum_damage = (
            incoming_evaluation.get(
                "maximum_damage",
                0
            )
        )

    if candidate.hp_max <= 0:

        remaining_hp_percent = 0.0

    else:

        remaining_hp_percent = (
            candidate.hp_current
            / candidate.hp_max
            * 100
        )

    expected_hp_after = (
        remaining_hp_percent
        - incoming_expected_percent
    )

    survival_margin = max(
        0.0,
        expected_hp_after
    )

    try:

        candidate_speed = (
            candidate.get_effective_stat(
                "SPE"
            )
        )

    except (
        AttributeError,
        TypeError,
        ValueError
    ):

        candidate_speed = (
            candidate.speed
        )

    try:

        player_speed = (
            player_pokemon.get_effective_stat(
                "SPE"
            )
        )

    except (
        AttributeError,
        TypeError,
        ValueError
    ):

        player_speed = (
            player_pokemon.speed
        )

    if candidate_speed > player_speed:

        speed_bonus = 8.0

    else:

        speed_bonus = 0.0

    if incoming_possible_ko:

        possible_ko_penalty = 20.0

    else:

        possible_ko_penalty = 0.0

    switching_cost = 12.0

    score = (
        candidate_damage
        + survival_margin
        * 0.50
        + remaining_hp_percent
        * 0.10
        + speed_bonus
        - possible_ko_penalty
        - switching_cost
    )

    #
    # Voluntary switching filters out candidates that are guaranteed
    # to faint. Forced replacement may still need to choose one when
    # every available replacement is threatened.
    #

    if incoming_guaranteed_ko:

        score = 0.01

    elif expected_hp_after <= 0.0:

        score *= 0.10

    return {
        "weight": max(
            0.01,
            score
        ),
        "possible_ko": (
            incoming_possible_ko
        ),
        "guaranteed_ko": (
            incoming_guaranteed_ko
        ),
        "expected_incoming_percent": (
            incoming_expected_percent
        ),
        "remaining_hp_percent": (
            remaining_hp_percent
        ),
        "expected_hp_after": (
            expected_hp_after
        ),
        "expected_damage_percent": (
            candidate_damage
        ),
        "candidate_speed": (
            candidate_speed
        ),
        "player_speed": (
            player_speed
        ),
        "speed_bonus": (
            speed_bonus
        ),
        "possible_ko_penalty": (
            possible_ko_penalty
        ),
        "switching_cost": (
            switching_cost
        ),
        "incoming_minimum_damage": (
            incoming_minimum_damage
        ),
        "incoming_estimated_damage": (
            incoming_estimated_damage
        ),
        "incoming_maximum_damage": (
            incoming_maximum_damage
        )
    }

def disconnect():

    connection_socket = (
        app.connection_socket
    )

    if connection_socket is not None:

        try:

            send_packet(
                {
                    "type": "DISCONNECT"
                }
            )

            flush_connection_send_buffer()

        except (
            OSError,
            AttributeError
        ):

            pass

    sockets = [
        app.connection_socket,
        app.ONLINE_connection_socket,
        app.LAN_HOST_server_socket,
        app.LAN_HOST_client_socket,
        app.LAN_JOIN_discovery_socket,
        app.LAN_JOIN_client_socket
    ]

    closed_socket_ids = set()

    for sock in sockets:

        if sock is None:

            continue

        socket_id = id(
            sock
        )

        if (
            socket_id
            in closed_socket_ids
        ):

            continue

        closed_socket_ids.add(
            socket_id
        )

        try:

            sock.shutdown(
                socket.SHUT_RDWR
            )

        except OSError:

            pass

        try:

            sock.close()

        except OSError:

            pass

    app.connection_socket = None
    app.connection_is_host = False
    app.connection_buffer = ""
    app.connection_send_buffer = b""

    app.multiplayer_transport = None

    app.ONLINE_connection_socket = None
    app.ONLINE_connected = False
    app.ONLINE_matched = False
    app.ONLINE_is_host = False
    app.ONLINE_room_code = ""
    app.ONLINE_status = None

    app.LAN_HOST_server_socket = None
    app.LAN_HOST_client_socket = None
    app.LAN_JOIN_discovery_socket = None
    app.LAN_JOIN_client_socket = None

    app.LAN_HOST_connected = False
    app.LAN_JOIN_connected = False
    app.LAN_HOST_is_host = False
    app.LAN_JOIN_is_host = False

    app.player_team = None
    app.opponent_team = None

    app.player_lead = None
    app.opponent_lead = None

    app.opponent_name = None
    app.opponent_sprite = None

    app.TEAM_PREVIEW_index = 0
    app.TEAM_PREVIEW_column = 0

    app.TEAM_SELECT_index = 0
    app.TEAM_SELECT_scroll = 0
    app.TEAM_SELECT_preview_team = []
    app.TEAM_SELECT_opponent_team = None
    app.TEAM_SELECT_team_sent = False

    app.selected_team_data = None

    app.TEAM_PREVIEW_ready_sent = False
    app.TEAM_PREVIEW_opponent_ready = False

    app.BATTLE_background_index = None

    app.BATTLE_initialized = False
    app.BATTLE_init_sent = False

    app.BATTLE_text = ""
    app.BATTLE_text_visible_characters = 0
    app.BATTLE_text_last_time = 0
    app.BATTLE_text_complete = False

    app.BATTLE_advance_requested = False

    app.BATTLE_player_pending_action = None
    app.BATTLE_opponent_pending_action = None

    app.BATTLE_turn_resolution = None
    app.BATTLE_turn_actions = []
    app.BATTLE_turn_events = []

    app.BATTLE_turn_event_index = 0
    app.BATTLE_resolution_ready = False
    app.BATTLE_current_event = None

    app.BATTLE_waiting_reason = None

    app.BATTLE_rematch_local_choice = None
    app.BATTLE_rematch_remote_choice = None
    app.BATTLE_rematch_decision_sent = False
    app.BATTLE_END_initialized = False

def is_multiplayer_connected():

    return (
        app.connection_socket
        is not None
    )


def is_lan_multiplayer():

    return (
        app.multiplayer_transport
        == "LAN"
    )


def is_online_multiplayer():

    return (
        app.multiplayer_transport
        == "ONLINE"
    )


def send_multiplayer_packet(
    packet
):

    return send_packet(
        packet
    )


def receive_multiplayer_packets():

    return recv_packets()

def get_move_accuracy_text(
    move
):

    try:

        accuracy = int(
            move.accuracy
        )

    except (
        AttributeError,
        TypeError,
        ValueError
    ):

        return "?"

    if accuracy == 0:

        return "YES"

    return str(
        accuracy
    )

def get_expected_connection_packet_types():

    common_packet_types = {
        "DISCONNECT",
        "NETWORK_ERROR"
    }

    state_packet_types = {
        ONLINE_HOST: {
            "ROOM_CREATED",
            "MATCH_FOUND",
            "ONLINE_ERROR"
        },
        ONLINE_JOIN: {
            "ROOM_CREATED",
            "MATCH_FOUND",
            "ONLINE_ERROR"
        },
        TEAM_SELECT: {
            "TEAM"
        },
        TEAM_PREVIEW: {
            "LEAD"
        },
        BATTLE_START: {
            "BATTLE_INIT",
            "BATTLE_ADVANCE_REQUEST",
            "BATTLE_ADVANCE"
        },
        BATTLE_WAITING_FOR_OPPONENT: {
            "BATTLE_ACTION",
            "BATTLE_TURN_RESOLUTION",
            "BATTLE_FORCED_SWITCH_CHOICE",
            "BATTLE_FORCED_SWITCH_RESOLUTION"
        },
        BATTLE_END: {
            "BATTLE_REMATCH_CHOICE",
            "BATTLE_REMATCH_DECISION"
        }
    }

    expected_packet_types = set(
        common_packet_types
    )

    expected_packet_types.update(
        state_packet_types.get(
            app.state,
            set()
        )
    )

    return expected_packet_types

def disconnect_multiplayer():

    disconnect()
    
def get_loaded_pokemon():

    pokemon = []
    seen = set()

    def add_pokemon(
        loaded_pokemon
    ):

        if loaded_pokemon is None:
            return

        pokemon_id = id(
            loaded_pokemon
        )

        if pokemon_id in seen:
            return

        pokemon.append(
            loaded_pokemon
        )

        seen.add(
            pokemon_id
        )

    def add_team(
        team
    ):

        for loaded_pokemon in (
            team
            or []
        ):

            add_pokemon(
                loaded_pokemon
            )

    add_team(
        app.player_team
    )

    add_team(
        app.opponent_team
    )

    add_team(
        app.TEAM_SELECT_preview_team
    )

    add_team(
        app.SINGLE_MENU_TRAINER_preview_team
    )

    add_team(
        app.SINGLE_MENU_TRAINER_my_team_preview
    )

    add_team(
        app.SPECIES_EDIT_preview_pokemon
    )

    add_pokemon(
        app.DAMAGE_CALCULATOR_attacker
    )

    add_pokemon(
        app.DAMAGE_CALCULATOR_defender
    )

    add_pokemon(
        app.PKMN_INFO_pokemon
    )

    return pokemon

TYPE_SHEET = None
TYPE_ICON_WIDTH = 32
TYPE_ICON_HEIGHT = 16
TYPE_ALPHA_KEY = (255, 0, 228)
TYPE_POSITIONS = {
    "Normal":   (0, 0),
    "Fighting": (1, 0),
    "Flying":   (2, 0),
    "Poison":   (3, 0),
    "Ground":   (0, 1),
    "Rock":     (1, 1),
    "Bug":      (2, 1),
    "Ghost":    (3, 1),
    "Steel":    (0, 2),
    "Fairy":    (1, 2),
    "Fire":     (2, 2),
    "Water":    (3, 2),
    "Grass":    (0, 3),
    "Electric": (1, 3),
    "Psychic":  (2, 3),
    "Ice":      (3, 3),
    "Dragon":   (0, 4),
    "Dark":     (1, 4)
}
def load_type_sheet():
    global TYPE_SHEET
    if TYPE_SHEET is not None:
        return
    filepath = os.path.join(
        TEXT_ROOT,
        "sprites",
        "types.png"
    )
    TYPE_SHEET = pygame.image.load(
        filepath
    ).convert()
    TYPE_SHEET.set_colorkey(
        TYPE_ALPHA_KEY
    )
def get_type_icon(
    type_name
):
    load_type_sheet()
    column, row = TYPE_POSITIONS[type_name]
    rect = pygame.Rect(
        column * TYPE_ICON_WIDTH,
        row * TYPE_ICON_HEIGHT,
        TYPE_ICON_WIDTH,
        TYPE_ICON_HEIGHT
    )
    return TYPE_SHEET.subsurface(rect)


def send_packet(
    packet
):

    if (
        app.connection_socket
        is None
    ):

        return False

    if not isinstance(
        packet,
        dict
    ):

        return False

    try:

        packet_data = (
            (
                json.dumps(
                    packet
                )
                + "\n"
            ).encode(
                "utf-8"
            )
        )

    except (
        TypeError,
        ValueError
    ):

        return False

    if not isinstance(
        app.connection_send_buffer,
        bytes
    ):

        app.connection_send_buffer = b""

    app.connection_send_buffer += (
        packet_data
    )

    return (
        flush_connection_send_buffer()
    )

def recv_packets():

    if (
        app.connection_socket
        is None
    ):

        app.connection_pending_packets = []
        app.connection_pending_socket_id = None

        return []

    current_socket_id = id(
        app.connection_socket
    )

    if (
        app.connection_pending_socket_id
        != current_socket_id
    ):

        app.connection_pending_packets = []

        app.connection_pending_socket_id = (
            current_socket_id
        )

    if not isinstance(
        app.connection_pending_packets,
        list
    ):

        app.connection_pending_packets = []

    send_ok = (
        flush_connection_send_buffer()
    )

    if not send_ok:

        app.connection_pending_packets.append(
            {
                "type": "DISCONNECT"
            }
        )

    else:

        while True:

            try:

                data = (
                    app.connection_socket.recv(
                        8192
                    )
                )

            except BlockingIOError:

                break

            except (
                ConnectionResetError,
                OSError
            ):

                app.connection_pending_packets.append(
                    {
                        "type": "DISCONNECT"
                    }
                )

                break

            if data == b"":

                app.connection_pending_packets.append(
                    {
                        "type": "DISCONNECT"
                    }
                )

                break

            try:

                decoded_data = (
                    data.decode(
                        "utf-8"
                    )
                )

            except UnicodeDecodeError:

                app.connection_pending_packets.append(
                    {
                        "type": "NETWORK_ERROR",
                        "message": "INVALID UTF-8"
                    }
                )

                break

            app.connection_buffer += (
                decoded_data
            )

            if len(
                data
            ) < 8192:

                break

    while (
        "\n"
        in app.connection_buffer
    ):

        line, app.connection_buffer = (
            app.connection_buffer.split(
                "\n",
                1
            )
        )

        if not line:

            continue

        try:

            packet = (
                json.loads(
                    line
                )
            )

        except json.JSONDecodeError:

            app.connection_pending_packets.append(
                {
                    "type": "NETWORK_ERROR",
                    "message": "INVALID PACKET"
                }
            )

            continue

        if isinstance(
            packet,
            dict
        ):

            app.connection_pending_packets.append(
                packet
            )

    expected_packet_types = (
        get_expected_connection_packet_types()
    )

    returned_packets = []
    remaining_packets = []

    for packet in (
        app.connection_pending_packets
    ):

        if not isinstance(
            packet,
            dict
        ):

            continue

        packet_type = (
            packet.get(
                "type"
            )
        )

        if (
            packet_type
            in expected_packet_types
        ):

            returned_packets.append(
                packet
            )

        else:

            remaining_packets.append(
                packet
            )

    app.connection_pending_packets = (
        remaining_packets
    )

    return returned_packets

SPECIES = {}
def load_species():

    global SPECIES

    if SPECIES:

        return

    filepath = os.path.join(
        TEXT_ROOT,
        "data",
        "pkmn_stats.json"
    )

    with open(
        filepath,
        "r",
        encoding="utf-8"
    ) as infile:

        data = json.load(
            infile
        )

    for species_data in data["pokemon"]:

        species = PokemonSpecies(
            no=species_data["no"],
            name=species_data["name"].upper(),
            types=species_data["types"],
            stats=species_data["stats"],
            moves=species_data["moves"],
            evolution=species_data.get("evolution")
        )

        SPECIES[
            species.no
        ] = species

    # Resolve ancestry only after every species has been loaded.
    # Preserve each species' canonical moves; never inherit from siblings.
    species_by_name = {
        species.name: species
        for species in SPECIES.values()
    }

    def collect_available_moves(species, visiting):
        if species.name in visiting:
            raise ValueError(
                f"Evolution cycle involving {species.name}"
            )

        result = list(species.moves)
        parent_name = species.evolution.get("from")

        if parent_name is not None:
            parent = species_by_name.get(str(parent_name).upper())
            if parent is None:
                raise ValueError(
                    f"Missing evolution parent {parent_name} for {species.name}"
                )
            result.extend(
                collect_available_moves(
                    parent,
                    visiting | {species.name}
                )
            )

        # Preserve the evolved species' move order, then append ancestor
        # moves in order, without duplicates.
        return list(dict.fromkeys(result))

    for species in SPECIES.values():
        species.available_moves = collect_available_moves(
            species,
            set()
        )

def get_species(pokedex_number):
    load_species()
    return SPECIES.get(pokedex_number)
def generate_list_names_dex_numbers():
    load_species()
    for species in SPECIES.values():
        print(f"PKMN_{species.name.upper().replace(' ', '_')} = {species.no}")


MOVE_DATA = {}
def load_moves():

    global MOVE_DATA

    if MOVE_DATA:

        return

    filepath = os.path.join(
        TEXT_ROOT,
        "data",
        "pkmn_moves.json"
    )

    with open(
        filepath,
        "r",
        encoding="utf-8"
    ) as infile:

        data = (
            json.load(
                infile
            )[
                "moves"
            ]
        )

    for name, move_data in data.items():

        MOVE_DATA[
            name
        ] = Move(
            name=name,
            move_type=(
                move_data[
                    "type"
                ]
            ),
            category=(
                move_data[
                    "category"
                ]
            ),
            accuracy=(
                move_data[
                    "accuracy"
                ]
            ),
            power=(
                move_data[
                    "power"
                ]
            ),
            priority=(
                move_data.get(
                    "priority",
                    0
                )
            ),
            note=(
                move_data.get(
                    "note",
                    ""
                )
            ),
            description=(
                move_data.get(
                    "description",
                    ""
                )
            ),
            effects=(
                move_data.get(
                    "effects",
                    []
                )
            ),
            critical_stage=(
                move_data.get(
                    "critical_stage",
                    0
                )
            ),
            always_critical=(
                move_data.get(
                    "always_critical",
                    False
                )
            ),
            thaws_user_if_frozen=(
                move_data.get(
                    "thaws_user_if_frozen",
                    False
                )
            )
        )

def resolve_battle_critical_stage_effect(
    side,
    pokemon_index,
    move_index,
    move,
    simulated_stat_modifiers
):


    effects = getattr(
        move,
        "effects",
        []
    )


    if not isinstance(
        effects,
        list
    ):


        return []


    critical_effect = None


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
            == "CRITICAL_STAGE"
            and
            effect.get(
                "target"
            )
            == "SELF"
        ):


            critical_effect = effect
            break


    if critical_effect is None:


        return []


    side_modifiers = (
        simulated_stat_modifiers.get(
            side,
            []
        )
    )


    if not (
        0
        <= pokemon_index
        < len(
            side_modifiers
        )
    ):


        return []


    modifiers = (
        side_modifiers[
            pokemon_index
        ]
    )


    if not isinstance(
        modifiers,
        dict
    ):


        return []


    try:


        old_stage = int(
            modifiers.get(
                "CRIT",
                0
            )
        )


    except (
        TypeError,
        ValueError
    ):


        old_stage = 0


    old_stage = max(
        0,
        min(
            2,
            old_stage
        )
    )


    try:


        requested_stages = int(
            critical_effect.get(
                "stages",
                0
            )
        )


    except (
        TypeError,
        ValueError
    ):


        requested_stages = 0


    requested_stages = max(
        0,
        requested_stages
    )


    #
    # Focus Energy does not stack.
    #


    if old_stage > 0:


        new_stage = old_stage
        applied = False


    else:


        new_stage = min(
            2,
            requested_stages
        )


        applied = (
            new_stage > old_stage
        )


    modifiers[
        "CRIT"
    ] = new_stage


    return [
        {
            "type": "CRITICAL_STAGE_CHANGE",
            "side": side,
            "pokemon_index": pokemon_index,
            "move_index": move_index,
            "move_name": move.name,
            "old_stage": old_stage,
            "new_stage": new_stage,
            "applied_stages": (
                new_stage - old_stage
            ),
            "applied": applied
        }
    ]

def roll_battle_move_critical(
    attacker,
    move
):


    #
    # Read the move's inherent critical-hit stage.
    #


    try:


        move_critical_stage = int(
            getattr(
                move,
                "critical_stage",
                0
            )
        )


    except (
        TypeError,
        ValueError
    ):


        move_critical_stage = 0


    #
    # Read the attacker's temporary critical-hit bonus.
    #


    try:


        attacker_critical_stage = int(
            getattr(
                attacker,
                "critical_stage_modifier",
                0
            )
        )


    except (
        TypeError,
        ValueError
    ):


        attacker_critical_stage = 0


    #
    # Combine the move's critical stage with the
    # attacker's temporary bonus.
    #


    critical_stage = max(
        0,
        min(
            3,
            move_critical_stage
            + attacker_critical_stage
        )
    )


    always_critical = bool(
        getattr(
            move,
            "always_critical",
            False
        )
    )


    #
    # Stage 3 guarantees a critical hit.
    #


    if (
        always_critical
        or
        critical_stage >= 3
    ):


        return {
            "critical_hit": True,
            "critical_stage": critical_stage,
            "critical_chance": 1.0,
            "critical_roll": None,
            "critical_roll_max": None
        }


    critical_roll_maximums = {
        0: 24,
        1: 8,
        2: 2
    }


    critical_roll_max = (
        critical_roll_maximums.get(
            critical_stage,
            24
        )
    )


    critical_roll = (
        random.randint(
            1,
            critical_roll_max
        )
    )


    return {
        "critical_hit": (
            critical_roll
            == 1
        ),
        "critical_stage": critical_stage,
        "critical_chance": (
            1
            / critical_roll_max
        ),
        "critical_roll": critical_roll,
        "critical_roll_max": (
            critical_roll_max
        )
    }

def get_ai_move_critical_chance(
    move
):

    if move is None:

        return 0.0

    always_critical = bool(
        getattr(
            move,
            "always_critical",
            False
        )
    )

    if always_critical:

        return 1.0

    try:

        critical_stage = int(
            getattr(
                move,
                "critical_stage",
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
            3,
            critical_stage
        )
    )

    if critical_stage >= 3:

        return 1.0

    critical_chances = {
        0: (
            1
            / 24
        ),
        1: (
            1
            / 8
        ),
        2: (
            1
            / 2
        )
    }

    return (
        critical_chances.get(
            critical_stage,
            1 / 24
        )
    )

def get_move_note_text(
    move
):

    try:

        description = str(
            move.description
        ).strip()

    except AttributeError:

        description = ""

    if description != "":

        return description.upper()

    try:

        note = str(
            move.note
        ).strip()

    except AttributeError:

        note = ""

    if note != "":

        return note.upper()

    return "-"

def get_move(name):
    load_moves()
    return MOVE_DATA.get(name)

def get_local_ip():

    temp_socket = socket.socket(
        socket.AF_INET,
        socket.SOCK_DGRAM
    )

    temp_socket.connect(
        ("8.8.8.8", 80)
    )

    ip_address = (
        temp_socket.getsockname()[0]
    )

    temp_socket.close()

    return ip_address

def broadcast_host():

    broadcast_socket = socket.socket(
        socket.AF_INET,
        socket.SOCK_DGRAM
    )

    broadcast_socket.setsockopt(
        socket.SOL_SOCKET,
        socket.SO_BROADCAST,
        1
    )

    broadcast_socket.sendto(
        b"KOBE_TICTACTOE_HOST",
        ("<broadcast>", NUM_DISCOVERY_PORT)
    )

    broadcast_socket.close()

def listen_for_hosts():

    try:

        discovery_socket = socket.socket(
            socket.AF_INET,
            socket.SOCK_DGRAM
        )

        discovery_socket.bind(
            ("", NUM_DISCOVERY_PORT)
        )

        discovery_socket.setblocking(False)

        return discovery_socket

    except OSError:

        return None

def create_server(
    ip_address
):

    server_socket = (
        socket.socket(
            socket.AF_INET,
            socket.SOCK_STREAM
        )
    )

    server_socket.setsockopt(
        socket.SOL_SOCKET,
        socket.SO_REUSEADDR,
        1
    )

    try:

        server_socket.bind(
            (
                ip_address,
                NUM_PORT
            )
        )

        server_socket.listen(
            1
        )

        server_socket.setblocking(
            False
        )

    except OSError:

        try:

            server_socket.close()

        except OSError:

            pass

        raise

    return server_socket

def connect_to_server(
    host_ip
):

    client_socket = (
        socket.socket(
            socket.AF_INET,
            socket.SOCK_STREAM
        )
    )

    client_socket.settimeout(
        2
    )

    try:

        client_socket.connect(
            (
                host_ip,
                NUM_PORT
            )
        )

        client_socket.setblocking(
            False
        )

    except OSError:

        try:

            client_socket.close()

        except OSError:

            pass

        raise

    return client_socket

def flush_connection_send_buffer():

    if (
        app.connection_socket
        is None
    ):

        return False

    if not isinstance(
        app.connection_send_buffer,
        bytes
    ):

        app.connection_send_buffer = b""

    while len(
        app.connection_send_buffer
    ) > 0:

        try:

            sent_count = (
                app.connection_socket.send(
                    app.connection_send_buffer
                )
            )

        except BlockingIOError:

            return True

        except (
            BrokenPipeError,
            ConnectionResetError,
            OSError
        ):

            return False

        if sent_count <= 0:

            return False

        app.connection_send_buffer = (
            app.connection_send_buffer[
                sent_count:
            ]
        )

    return True

def connect_to_online_relay():

    relay_socket = (
        socket.socket(
            socket.AF_INET,
            socket.SOCK_STREAM
        )
    )

    relay_socket.settimeout(
        5
    )

    try:

        relay_socket.connect(
            (
                ONLINE_RELAY_HOST,
                ONLINE_RELAY_PORT
            )
        )

    except OSError:

        relay_socket.close()

        return None

    relay_socket.setblocking(
        False
    )

    return relay_socket

def create_online_room():

    disconnect()

    relay_socket = (
        connect_to_online_relay()
    )

    if relay_socket is None:

        app.ONLINE_error = (
            "RELAY UNAVAILABLE"
        )

        return False

    app.connection_socket = (
        relay_socket
    )

    app.connection_is_host = True
    app.connection_buffer = ""
    app.connection_send_buffer = b""

    app.multiplayer_transport = (
        "ONLINE"
    )

    app.ONLINE_connection_socket = (
        relay_socket
    )

    app.ONLINE_connected = True
    app.ONLINE_matched = False
    app.ONLINE_is_host = True

    app.ONLINE_room_code = ""
    app.ONLINE_error = None

    app.ONLINE_status = (
        "CREATING ROOM"
    )

    sent = (
        send_packet(
            {
                "type": "CREATE_ROOM"
            }
        )
    )

    if not sent:

        disconnect()

        app.ONLINE_error = (
            "CONNECTION FAILED"
        )

        app.ONLINE_status = (
            "FAILED"
        )

        return False

    return True

def join_online_room(
    room_code
):

    room_code = str(
        room_code
    ).strip().upper()

    if len(
        room_code
    ) != ONLINE_ROOM_CODE_LENGTH:

        app.ONLINE_error = (
            "INVALID ROOM CODE"
        )

        return False

    disconnect()

    relay_socket = (
        connect_to_online_relay()
    )

    if relay_socket is None:

        app.ONLINE_error = (
            "RELAY UNAVAILABLE"
        )

        return False

    app.connection_socket = (
        relay_socket
    )

    app.connection_is_host = False
    app.connection_buffer = ""
    app.connection_send_buffer = b""

    app.multiplayer_transport = (
        "ONLINE"
    )

    app.ONLINE_connection_socket = (
        relay_socket
    )

    app.ONLINE_connected = True
    app.ONLINE_matched = False
    app.ONLINE_is_host = False

    app.ONLINE_room_code = (
        room_code
    )

    app.ONLINE_error = None

    app.ONLINE_status = (
        "JOINING ROOM"
    )

    sent = (
        send_packet(
            {
                "type": "JOIN_ROOM",
                "room_code": room_code
            }
        )
    )

    if not sent:

        disconnect()

        app.ONLINE_error = (
            "CONNECTION FAILED"
        )

        app.ONLINE_status = (
            "FAILED"
        )

        return False

    return True

def load_gyms():

    filepath = os.path.join(
        TEXT_ROOT,
        "data",
        "gyms.json"
    )

    with open(
        filepath,
        "r",
        encoding="utf-8"
    ) as infile:

        return json.load(
            infile
        )

def calculate_damage(
    attacker,
    defender,
    move,
    random_multiplier,
    critical_hit=False
):

    if (
        attacker is None
        or
        defender is None
        or
        move is None
    ):

        return 0

    if (
        move.category
        == "Physical"
    ):

        attack_stat = (
            get_damage_stat_with_critical_rules(
                pokemon=attacker,
                stat_name="ATK",
                critical_hit=critical_hit,
                attacker_stat=True
            )
        )

        defense_stat = (
            get_damage_stat_with_critical_rules(
                pokemon=defender,
                stat_name="DEF",
                critical_hit=critical_hit,
                attacker_stat=False
            )
        )

    elif (
        move.category
        == "Special"
    ):

        attack_stat = (
            get_damage_stat_with_critical_rules(
                pokemon=attacker,
                stat_name="SPA",
                critical_hit=critical_hit,
                attacker_stat=True
            )
        )

        defense_stat = (
            get_damage_stat_with_critical_rules(
                pokemon=defender,
                stat_name="SPD",
                critical_hit=critical_hit,
                attacker_stat=False
            )
        )

    else:

        return 0

    defense_stat = max(
        1,
        defense_stat
    )

    stab = 1.0

    if (
        move.type
        in attacker.species.types
    ):

        stab = 1.5

    effectiveness = (
        combined_effectiveness(
            move.type,
            defender.species.types
        )
    )

    if effectiveness == 0.0:

        return 0

    if critical_hit:

        critical_multiplier = 1.5

    else:

        critical_multiplier = 1.0

    #
    # Burn reduces damage from Physical moves by 50%.
    #
    # The Attack stat itself remains unchanged. This allows other
    # systems to inspect the Pokemon's actual effective Attack while
    # the damage calculation applies the burn penalty.
    #

    attacker_status = (
        normalize_ai_status(
            getattr(
                attacker,
                "status",
                None
            )
        )
    )

    if (
        move.category
        == "Physical"
        and
        attacker_status
        == "BURN"
    ):

        burn_multiplier = 0.5

    else:

        burn_multiplier = 1.0

    base_damage = (
        2
        + math.floor(
            (
                (
                    attack_stat
                    / defense_stat
                )
                * move.power
                * (
                    2
                    + math.floor(
                        (
                            2
                            * attacker.level
                        )
                        / 5
                    )
                )
            )
            / 50
        )
    )

    damage = math.floor(
        base_damage
        * stab
        * effectiveness
        * critical_multiplier
        * random_multiplier
        * burn_multiplier
    )

    #
    # A successful damaging move with nonzero effectiveness deals
    # at least 1 HP.
    #

    if (
        move.power
        > 0
        and
        damage
        < 1
    ):

        damage = 1

    return damage

def get_ai_burn_effect_evaluation(
    attacker,
    defender,
    move,
    minimum_roll_ko=False
):

    result = {
        "score": 0.0,
        "base_value": 0.0,
        "residual_value": 0.0,
        "physical_reduction_value": 0.0,
        "effect_chance": 0,
        "eligible": False,
        "reason": "NO_BURN_EFFECT"
    }

    if (
        attacker is None
        or
        defender is None
        or
        move is None
    ):

        result[
            "reason"
        ] = "INVALID"

        return result

    effects = getattr(
        move,
        "effects",
        []
    )

    if not isinstance(
        effects,
        list
    ):

        return result

    burn_effects = []

    for effect in effects:

        if not isinstance(
            effect,
            dict
        ):

            continue

        effect_type = str(
            effect.get(
                "effect",
                ""
            )
        ).strip().upper()

        requested_status = (
            normalize_ai_status(
                effect.get(
                    "status"
                )
            )
        )

        effect_target = str(
            effect.get(
                "target",
                ""
            )
        ).strip().upper()

        if (
            effect_type
            != "STATUS"
            or
            requested_status
            != "BURN"
            or
            effect_target
            != "OPPONENT"
        ):

            continue

        burn_effects.append(
            effect
        )

    if len(
        burn_effects
    ) == 0:

        return result

    #
    # Opponent-targeted burn does not apply when the damaging move
    # already guarantees the knockout with its minimum roll.
    #

    if minimum_roll_ko:

        result[
            "reason"
        ] = "TARGET_KO"

        return result

    defender_status = (
        normalize_ai_status(
            getattr(
                defender,
                "status",
                None
            )
        )
    )

    if defender_status is not None:

        result[
            "reason"
        ] = "ALREADY_STATUS"

        return result

    try:

        defender_types = {
            str(
                type_name
            ).strip().upper()
            for type_name
            in defender.species.types
        }

    except (
        AttributeError,
        TypeError
    ):

        defender_types = set()

    if "FIRE" in defender_types:

        result[
            "reason"
        ] = "FIRE_IMMUNE"

        return result

    eligible_effects = []

    for effect in burn_effects:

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
            in defender_types
        ):

            continue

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

        blocked_target_types = {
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

        if len(
            defender_types.intersection(
                blocked_target_types
            )
        ) > 0:

            continue

        eligible_effects.append(
            effect
        )

    if len(
        eligible_effects
    ) == 0:

        result[
            "reason"
        ] = "MOVE_IMMUNITY"

        return result

    if defender.hp_max <= 0:

        defender_hp_percent = 0.0

    else:

        defender_hp_percent = (
            defender.hp_current
            / defender.hp_max
            * 100
        )

    #
    # Burn deals 1/16 maximum HP each turn.
    #
    # Value about two future turns of burn damage, then reduce that
    # value when the target is already close to fainting.
    #

    if defender_hp_percent > 50.0:

        residual_value = 12.5

    elif defender_hp_percent > 25.0:

        residual_value = 8.0

    elif defender_hp_percent > 6.25:

        residual_value = 4.0

    else:

        residual_value = 1.5

    #
    # Calculate how much immediate Physical damage burn would
    # prevent.
    #
    # This examines every Physical move known by the target and
    # uses its strongest estimated damage against the AI Pokemon.
    #

    best_physical_percent = 0.0

    for defender_move in getattr(
        defender,
        "moves",
        []
    ):

        if (
            getattr(
                defender_move,
                "category",
                None
            )
            != "Physical"
        ):

            continue

        try:

            physical_damage = (
                calculate_damage(
                    defender,
                    attacker,
                    defender_move,
                    0.925,
                    critical_hit=False
                )
            )

        except Exception:

            physical_damage = 0

        if attacker.hp_max <= 0:

            physical_percent = 0.0

        else:

            physical_percent = (
                physical_damage
                / attacker.hp_max
                * 100
            )

        best_physical_percent = max(
            best_physical_percent,
            physical_percent
        )

    #
    # Burn would halve that Physical damage.
    #
    # Cap the direct AI score so unusually large damage estimates
    # do not make Will-O-Wisp dominate every decision.
    #

    physical_reduction_value = min(
        30.0,
        best_physical_percent
        * 0.50
    )

    base_value = (
        residual_value
        + physical_reduction_value
    )

    effect_groups = {}

    for effect in eligible_effects:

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

    total_score = 0.0
    highest_effect_chance = 0

    for grouped_effects in effect_groups.values():

        if len(
            grouped_effects
        ) == 0:

            continue

        try:

            effect_chance = int(
                grouped_effects[
                    0
                ].get(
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

        highest_effect_chance = max(
            highest_effect_chance,
            effect_chance
        )

        total_score += (
            base_value
            * effect_chance
            / 100
        )

    result[
        "score"
    ] = total_score

    result[
        "base_value"
    ] = base_value

    result[
        "residual_value"
    ] = residual_value

    result[
        "physical_reduction_value"
    ] = physical_reduction_value

    result[
        "effect_chance"
    ] = highest_effect_chance

    result[
        "eligible"
    ] = True

    result[
        "reason"
    ] = None

    return result

def calculate_damage_percent_range(
    attacker,
    defender,
    move
):

    min_damage = calculate_damage(
        attacker,
        defender,
        move,
        0.85
    )

    max_damage = calculate_damage(
        attacker,
        defender,
        move,
        1.0
    )

    min_percent = (
        min_damage
        /
        defender.hp_max
        * 100
    )

    max_percent = (
        max_damage
        /
        defender.hp_max
        * 100
    )

    return (
        min_percent,
        max_percent
    )