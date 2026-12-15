from constants import *
from func import *
from pkmn import *
from font import Font
from handle_event import *

cursor = None
bracket = None
battle_background_sheet = None
battle_frame = None
trainer_back_sheet = None
pokeball_sheet = None
battle_player_hp_box = None
battle_opponent_hp_box = None
battle_hp_fill = None
battle_hp_font = None
battle_status_sheet = None
battle_status_sprite_cache = {}

BATTLE_BUFF_SHEET = None
BATTLE_BUFF_ICON_CACHE = {}

BATTLE_BUFF_ICON_SIZE = 32
BATTLE_BUFF_ICON_Y = 24
BATTLE_BUFF_ICON_START_X = 8
BATTLE_BUFF_ICON_SPACING = 40

BATTLE_BUFF_STAT_COLUMNS = {
    "MIX": 0,
    "ATK": 1,
    "DEF": 2,
    "SPE": 3,
    "SPA": 4,
    "SPD": 5,
    "ACC": 6,
    "EVA": 7
}


def draw():

    if app.state == LAUNCHER_MENU:

        draw_LAUNCHER_MENU()

    elif app.state == BATTLE_OUTCOME_TEXT:

        draw_BATTLE_OUTCOME_TEXT()

    elif app.state == BATTLE_DETAILS:

        draw_BATTLE_DETAILS()

    elif app.state == LAN_HOST_JOIN:

        draw_LAN_HOST_JOIN()

    elif app.state == LAN_HOST:

        draw_LAN_HOST()

    elif app.state == LAN_JOIN:

        draw_LAN_JOIN()

    elif app.state == ONLINE_MENU:

        draw_ONLINE_MENU()

    elif app.state == ONLINE_HOST:

        draw_ONLINE_HOST()

    elif app.state == ONLINE_JOIN:

        draw_ONLINE_JOIN()

    elif app.state == TEAM_PREVIEW:

        draw_TEAM_PREVIEW()

    elif app.state == BATTLE_START:

        draw_BATTLE_START()

    elif (
        app.state
        == BATTLE_INTRO_PLAYERS_EXIT
    ):

        draw_BATTLE_INTRO_PLAYERS_EXIT()

    elif (
        app.state
        == BATTLE_INTRO_POKEBALL_THROW
    ):

        draw_BATTLE_INTRO_POKEBALL_THROW()

    elif (
        app.state
        == BATTLE_INTRO_POKEMON_APPEAR
    ):

        draw_BATTLE_INTRO_POKEMON_APPEAR()

    elif app.state == BATTLE_PRE_TURN:

        draw_BATTLE_PRE_TURN()

    elif app.state == BATTLE_COMMAND:

        draw_BATTLE_COMMAND()

    elif app.state == BATTLE_MOVE_SELECT:

        draw_BATTLE_MOVE_SELECT()

    elif app.state == BATTLE_POKEMON_SELECT:

        draw_BATTLE_POKEMON_SELECT()

    elif app.state == BATTLE_INFO_SELECT:

        draw_BATTLE_INFO_SELECT()

    elif app.state == BATTLE_CALCULATOR_SELECT:

        draw_BATTLE_CALCULATOR_SELECT()

    elif app.state == BATTLE_AI_SELECT_ACTION:

        draw_BATTLE_AI_SELECT_ACTION()

    elif app.state == BATTLE_RESOLVE_TURN:

        draw_BATTLE_RESOLVE_TURN()

    elif (
        app.state
        == BATTLE_PRESENT_NEXT_EVENT
    ):

        draw_resolved_battlefield()

    elif app.state == BATTLE_SWITCH:

        draw_BATTLE_SWITCH()

    elif app.state == BATTLE_MOVE_TEXT:

        draw_BATTLE_MOVE_TEXT()

    elif app.state == BATTLE_MOVE_ANIMATION:

        draw_BATTLE_MOVE_ANIMATION()

    elif app.state == BATTLE_DAMAGE:

        draw_BATTLE_DAMAGE()

    elif app.state == BATTLE_FAINT:

        draw_BATTLE_FAINT()

    elif app.state == BATTLE_FORCE_SWITCH:

        draw_BATTLE_FORCE_SWITCH()

    elif app.state == BATTLE_AI_FORCE_SWITCH:

        draw_BATTLE_AI_FORCE_SWITCH()

    elif (
        app.state
        == BATTLE_WAITING_FOR_OPPONENT
    ):

        draw_BATTLE_WAITING_FOR_OPPONENT()

    elif app.state == TEAM_SELECT:

        draw_TEAM_SELECT()

    elif app.state == OPTIONS:

        draw_OPTIONS()

    elif app.state == KEYBOARD:

        draw_KEYBOARD()

    elif app.state == OPTIONS_MUSIC:

        draw_OPTIONS_MUSIC()

    elif app.state == SINGLE_MENU:

        draw_SINGLE_MENU()

    elif app.state == SINGLE_MENU_TRAINER:

        draw_SINGLE_MENU_TRAINER()

    elif app.state == BATTLE_END:

        draw_BATTLE_END()

    elif app.state == SINGLE_BRACKET:

        draw_SINGLE_BRACKET()

    elif app.state == SINGLE_DEFEND_GYM:

        draw_SINGLE_DEFEND_GYM()

    elif app.state == DAMAGE_CALCULATOR:

        draw_DAMAGE_CALCULATOR()

    elif app.state == PKMN_INFO:

        draw_PKMN_INFO()

    elif app.state == SPECIES_EDIT:

        draw_SPECIES_EDIT()

    elif app.state == BATTLE_RESULT_TEXT:

        draw_BATTLE_RESULT_TEXT()

    elif (
        app.state
        == BATTLE_STAT_CHANGE_TEXT
    ):

        draw_BATTLE_STAT_CHANGE_TEXT()

    elif (
        app.state
        == BATTLE_STAT_CHANGE_TEXT
    ):

        draw_BATTLE_STAT_CHANGE_TEXT()

    draw_enemy_ai_debug_popup()


def load_battle_hud():

    global battle_player_hp_box
    global battle_opponent_hp_box
    global battle_hp_fill
    global battle_hp_font
    global battle_status_sheet

    if (
        battle_player_hp_box
        is None
    ):

        filepath = os.path.join(
            TEXT_ROOT,
            "sprites",
            "hp_plyr_0.png"
        )

        battle_player_hp_box = (
            pygame.image.load(
                filepath
            ).convert()
        )

        battle_player_hp_box.set_colorkey(
            COLOR_ALPHA_0
        )

    if (
        battle_opponent_hp_box
        is None
    ):

        filepath = os.path.join(
            TEXT_ROOT,
            "sprites",
            "hp_enemy_0.png"
        )

        battle_opponent_hp_box = (
            pygame.image.load(
                filepath
            ).convert()
        )

        battle_opponent_hp_box.set_colorkey(
            COLOR_ALPHA_0
        )

    if (
        battle_hp_fill
        is None
    ):

        filepath = os.path.join(
            TEXT_ROOT,
            "sprites",
            "hpfill.png"
        )

        battle_hp_fill = (
            pygame.image.load(
                filepath
            ).convert()
        )

    if (
        battle_hp_font
        is None
    ):

        battle_hp_font = (
            Font(
                "font_hp.png",
                glyph_w=5,
                glyph_h=8,
                scale=1,
                spacing=5,
                row2="0123456789♂♀/'"
            )
        )

    if (
        battle_status_sheet
        is None
    ):

        filepath = os.path.join(
            TEXT_ROOT,
            "sprites",
            "status.png"
        )

        battle_status_sheet = (
            pygame.image.load(
                filepath
            ).convert()
        )

        #
        # status.png uses the same transparent color as the other
        # battle assets.
        #

        battle_status_sheet.set_colorkey(
            COLOR_ALPHA_0
        )

def get_battle_status_row(
    pokemon,
    displayed_hp=None
):

    if pokemon is None:

        return None

    #
    # During battle-damage presentation, hp_current may already be
    # zero while the visible HP bar is still draining.
    #
    # Use displayed_hp when supplied so the FAINT icon appears only
    # after the visible HP reaches zero.
    #

    if displayed_hp is None:

        displayed_hp = (
            pokemon.hp_current
        )

    try:

        displayed_hp = int(
            displayed_hp
        )

    except (
        TypeError,
        ValueError
    ):

        displayed_hp = (
            pokemon.hp_current
        )

    if displayed_hp <= 0:

        return (
            NUM_BATTLE_STATUS_FAINT_ROW
        )

    status = (
        Pokemon.normalize_status(
            pokemon.status
        )
    )

    status_rows = {
        TEXT_STATUS_SLEEP: (
            NUM_BATTLE_STATUS_SLEEP_ROW
        ),
        TEXT_STATUS_BURN: (
            NUM_BATTLE_STATUS_BURN_ROW
        ),
        TEXT_STATUS_FREEZE: (
            NUM_BATTLE_STATUS_FREEZE_ROW
        ),
        TEXT_STATUS_PARALYSIS: (
            NUM_BATTLE_STATUS_PARALYSIS_ROW
        ),
        TEXT_STATUS_POISON: (
            NUM_BATTLE_STATUS_POISON_ROW
        ),
        TEXT_STATUS_BAD_POISON: (
            NUM_BATTLE_STATUS_BAD_POISON_ROW
        )
    }

    return status_rows.get(
        status
    )

def get_battle_status_sprite(
    pokemon,
    displayed_hp=None
):

    load_battle_hud()

    if battle_status_sheet is None:

        return None

    status_row = (
        get_battle_status_row(
            pokemon,
            displayed_hp
        )
    )

    if status_row is None:

        return None

    if not (
        0
        <= status_row
        < NUM_BATTLE_STATUS_SPRITE_COUNT
    ):

        return None

    if (
        status_row
        in battle_status_sprite_cache
    ):

        return (
            battle_status_sprite_cache[
                status_row
            ]
        )

    source_rect = pygame.Rect(
        0,
        (
            status_row
            * NUM_BATTLE_STATUS_SPRITE_HEIGHT
        ),
        NUM_BATTLE_STATUS_SPRITE_WIDTH,
        NUM_BATTLE_STATUS_SPRITE_HEIGHT
    )

    if not (
        battle_status_sheet.get_rect().contains(
            source_rect
        )
    ):

        return None

    status_sprite = (
        battle_status_sheet.subsurface(
            source_rect
        ).copy()
    )

    status_sprite.set_colorkey(
        battle_status_sheet.get_colorkey()
    )

    battle_status_sprite_cache[
        status_row
    ] = (
        status_sprite
    )

    return status_sprite

def draw_battle_status_sprite(
    pokemon,
    displayed_hp,
    x,
    y
):

    status_sprite = (
        get_battle_status_sprite(
            pokemon,
            displayed_hp
        )
    )

    if status_sprite is None:

        return

    app.screen.blit(
        status_sprite,
        (
            x,
            y
        )
    )

def load_battle_buff_sheet():

    global BATTLE_BUFF_SHEET

    if BATTLE_BUFF_SHEET is not None:

        return

    filepath = os.path.join(
        TEXT_ROOT,
        "sprites",
        "buff.png"
    )

    BATTLE_BUFF_SHEET = (
        pygame.image.load(
            filepath
        ).convert()
    )

    background_color = (
        BATTLE_BUFF_SHEET.get_at(
            (
                0,
                0
            )
        )
    )

    BATTLE_BUFF_SHEET.set_colorkey(
        background_color
    )

def get_battle_buff_icon(
    stat_name,
    width,
    height
):

    load_battle_buff_sheet()

    cache_key = (
        stat_name,
        width,
        height
    )

    if (
        cache_key
        in BATTLE_BUFF_ICON_CACHE
    ):

        return (
            BATTLE_BUFF_ICON_CACHE[
                cache_key
            ]
        )

    column = (
        BATTLE_BUFF_STAT_COLUMNS.get(
            stat_name,
            0
        )
    )

    source_x = (
        BATTLE_BUFF_ICON_START_X
        + column
        * BATTLE_BUFF_ICON_SPACING
    )

    source_rect = pygame.Rect(
        source_x,
        BATTLE_BUFF_ICON_Y,
        BATTLE_BUFF_ICON_SIZE,
        BATTLE_BUFF_ICON_SIZE
    )

    icon = (
        BATTLE_BUFF_SHEET.subsurface(
            source_rect
        ).copy()
    )

    icon = pygame.transform.scale(
        icon,
        (
            width,
            height
        )
    )

    icon.set_alpha(
        128
    )

    BATTLE_BUFF_ICON_CACHE[
        cache_key
    ] = icon

    return icon

def get_battle_buff_stat_name(
    event
):

    if not isinstance(
        event,
        dict
    ):

        return "MIX"

    stat_names = (
        event.get(
            "stat_names",
            []
        )
    )

    if not isinstance(
        stat_names,
        list
    ):

        return "MIX"

    valid_stat_names = []

    for stat_name in stat_names:

        stat_name = str(
            stat_name
        ).upper()

        if (
            stat_name
            not in BATTLE_BUFF_STAT_COLUMNS
        ):

            continue

        if stat_name not in valid_stat_names:

            valid_stat_names.append(
                stat_name
            )

    if len(
        valid_stat_names
    ) == 1:

        return (
            valid_stat_names[
                0
            ]
        )

    return "MIX"

def get_battle_buff_sprite_data(
    event
):

    if not isinstance(
        event,
        dict
    ):

        return None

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

        return None

    team = (
        get_battle_side_team(
            side
        )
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

    if (
        side
        == TEXT_BATTLE_SIDE_0
    ):

        sprite = (
            pokemon.back_sprite
        )

        x = (
            X_BATTLE_INTRO_PLAYER_POKEMON
            + app.BATTLE_player_offset_x
        )

        y = (
            Y_BATTLE_INTRO_PLAYER_POKEMON_END
            + app.BATTLE_player_offset_y
        )

    elif (
        side
        == TEXT_BATTLE_SIDE_1
    ):

        if app.option_pkmn_animation:

            sprite = (
                pokemon.front_sprite_anim
            )

        else:

            sprite = (
                pokemon.front_sprite
            )

        x = (
            X_BATTLE_INTRO_OPPONENT_POKEMON
            + app.BATTLE_opponent_offset_x
        )

        y = (
            Y_BATTLE_INTRO_OPPONENT_POKEMON
            + app.BATTLE_opponent_offset_y
        )

    else:

        return None

    return {
        "sprite": sprite,
        "x": x,
        "y": y
    }

def draw_battle_buff_animation(
    event
):

    sprite_data = (
        get_battle_buff_sprite_data(
            event
        )
    )

    if sprite_data is None:

        return

    sprite = (
        sprite_data[
            "sprite"
        ]
    )

    sprite_x = (
        sprite_data[
            "x"
        ]
    )

    sprite_y = (
        sprite_data[
            "y"
        ]
    )

    if sprite is None:

        return

    width = (
        sprite.get_width()
    )

    height = (
        sprite.get_height()
    )

    if (
        width <= 0
        or
        height <= 0
    ):

        return

    start_time = (
        app.BATTLE_event_start_time
    )

    if start_time <= 0:

        return

    total_duration = (
        NUM_BATTLE_BUFF_RISE_DURATION
        + NUM_BATTLE_BUFF_RETURN_DURATION
    )

    if total_duration <= 0:

        return

    elapsed_time = (
        pygame.time.get_ticks()
        - start_time
    )

    progress = max(
        0.0,
        min(
            1.0,
            elapsed_time
            / total_duration
        )
    )

    stat_name = (
        get_battle_buff_stat_name(
            event
        )
    )

    icon = (
        get_battle_buff_icon(
            stat_name,
            width,
            height
        )
    )

    effect_surface = pygame.Surface(
        (
            width,
            height
        ),
        pygame.SRCALPHA
    )

    travel_offset = int(
        height
        * progress
    )

    animation_name = (
        event.get(
            "animation"
        )
    )

    if (
        animation_name
        == "DEBUFF"
    ):

        #
        # Debuffs flow downward.
        #

        effect_surface.blit(
            icon,
            (
                0,
                travel_offset
            )
        )

        effect_surface.blit(
            icon,
            (
                0,
                travel_offset
                - height
            )
        )

    else:

        #
        # Buffs flow upward.
        #

        effect_surface.blit(
            icon,
            (
                0,
                -travel_offset
            )
        )

        effect_surface.blit(
            icon,
            (
                0,
                height
                - travel_offset
            )
        )

    pokemon_mask = (
        pygame.mask.from_surface(
            sprite
        )
    )

    mask_surface = (
        pokemon_mask.to_surface(
            setcolor=(
                255,
                255,
                255,
                255
            ),
            unsetcolor=(
                0,
                0,
                0,
                0
            )
        ).convert_alpha()
    )

    effect_surface.blit(
        mask_surface,
        (
            0,
            0
        ),
        special_flags=(
            pygame.BLEND_RGBA_MULT
        )
    )

    if progress < 0.15:

        fade = (
            progress
            / 0.15
        )

    elif progress > 0.85:

        fade = (
            (
                1.0
                - progress
            )
            / 0.15
        )

    else:

        fade = 1.0

    effect_surface.set_alpha(
        int(
            255
            * max(
                0.0,
                min(
                    1.0,
                    fade
                )
            )
        )
    )

    app.screen.blit(
        effect_surface,
        (
            sprite_x,
            sprite_y
        )
    )

def init_draw():

    global cursor
    global bracket
    global battle_background_sheet
    global battle_frame
    global trainer_back_sheet
    global pokeball_sheet

    cursor_filepath = (
        os.path.join(
            TEXT_ROOT,
            "sprites",
            "cursor.png"
        )
    )

    cursor = (
        pygame.image.load(
            cursor_filepath
        ).convert()
    )

    cursor.set_colorkey(
        COLOR_ALPHA_0
    )

    bracket_filepath = (
        os.path.join(
            TEXT_ROOT,
            "sprites",
            "bracket.png"
        )
    )

    bracket = (
        pygame.image.load(
            bracket_filepath
        ).convert()
    )

    battle_background_filepath = (
        os.path.join(
            TEXT_ROOT,
            "sprites",
            "battlebackgrounds.png"
        )
    )

    battle_background_sheet = (
        pygame.image.load(
            battle_background_filepath
        ).convert()
    )

    battle_frame_filepath = (
        os.path.join(
            TEXT_ROOT,
            "sprites",
            "battleframe.png"
        )
    )

    battle_frame = (
        pygame.image.load(
            battle_frame_filepath
        ).convert()
    )

    trainer_back_filepath = (
        os.path.join(
            TEXT_ROOT,
            "sprites",
            "trainerback.png"
        )
    )

    trainer_back_sheet = (
        pygame.image.load(
            trainer_back_filepath
        ).convert()
    )

    trainer_back_sheet.set_colorkey(
        (
            112,
            192,
            160
        )
    )

    pokeball_filepath = (
        os.path.join(
            TEXT_ROOT,
            "sprites",
            "pokeballs.png"
        )
    )

    pokeball_sheet = (
        pygame.image.load(
            pokeball_filepath
        ).convert()
    )

    pokeball_sheet.set_colorkey(
        COLOR_ALPHA_0
    )


def get_pokeball_sprite(
    row,
    column=NUM_POKEBALL_NORMAL_COLUMN
):

    if (
        pokeball_sheet
        is None
    ):

        return None

    if not (
        0
        <= row
        < NUM_POKEBALL_ROWS
    ):

        return None

    if not (
        0
        <= column
        < NUM_POKEBALL_COLUMNS
    ):

        return None

    x = (
        column
        * NUM_POKEBALL_CELL_SIZE
    )

    y = (
        row
        * NUM_POKEBALL_CELL_SIZE
    )

    sprite_rect = (
        pygame.Rect(
            x,
            y,
            NUM_POKEBALL_SPRITE_SIZE,
            NUM_POKEBALL_SPRITE_SIZE
        )
    )

    return (
        pokeball_sheet.subsurface(
            sprite_rect
        )
    )

def should_draw_flashing_cursor():

    return (
        pygame.time.get_ticks()
        // 300
    ) % 2 == 0

def get_battle_background(
    background_index
):

    if (
        battle_background_sheet
        is None
    ):

        return None

    if not isinstance(
        background_index,
        int
    ):

        return None

    if not (
        0
        <= background_index
        < NUM_BATTLE_BACKGROUND_COUNT
    ):

        return None

    column = (
        background_index
        % NUM_BATTLE_BACKGROUND_COLUMNS
    )

    row = (
        background_index
        // NUM_BATTLE_BACKGROUND_COLUMNS
    )

    background_rect = (
        pygame.Rect(
            column
            * W_BATTLE_BACKGROUND,
            row
            * H_BATTLE_BACKGROUND,
            W_BATTLE_BACKGROUND,
            H_BATTLE_BACKGROUND
        )
    )

    return (
        battle_background_sheet.subsurface(
            background_rect
        )
    )

def get_trainer_back_sprite(
    player_sprite,
    display_column=(
        NUM_TRAINER_BACK_DISPLAY_COLUMN
    )
):

    if (
        trainer_back_sheet
        is None
    ):

        return None

    if not (
        0
        <= player_sprite
        < NUM_TRAINER_BACK_ROWS
    ):

        return None

    if not (
        0
        <= display_column
        < NUM_TRAINER_BACK_COLUMNS
    ):

        return None

    x = (
        display_column
        * NUM_TRAINER_BACK_CELL_SIZE
        + NUM_TRAINER_BACK_BORDER_SIZE
    )

    y = (
        player_sprite
        * NUM_TRAINER_BACK_CELL_SIZE
        + NUM_TRAINER_BACK_BORDER_SIZE
    )

    sprite_rect = (
        pygame.Rect(
            x,
            y,
            NUM_TRAINER_BACK_SPRITE_SIZE,
            NUM_TRAINER_BACK_SPRITE_SIZE
        )
    )

    return (
        trainer_back_sheet.subsurface(
            sprite_rect
        )
    )


def draw_battle_text():

    visible_character_count = (
        app.BATTLE_text_visible_characters
    )

    visible_text = (
        app.BATTLE_text[
            :visible_character_count
        ]
    )

    lines = (
        visible_text.split(
            "\n"
        )
    )

    for line_index, line in enumerate(
        lines
    ):

        app.font0.draw_text(
            app.screen,
            line,
            X_BATTLE_TEXT,
            (
                Y_BATTLE_TEXT
                + line_index
                * H_BATTLE_TEXT_LINE
            )
        )

def get_display_sprite(
    pokemon
):

    if app.option_fanart:

        if (
            pokemon.front_sprite_anim_state
            and
            pokemon.fanart_front_1
            is not None
        ):
            return (
                pokemon.fanart_front_1
            )

        if (
            pokemon.fanart_front_0
            is not None
        ):
            return (
                pokemon.fanart_front_0
            )

    if (
        app.option_pkmn_animation
    ):
        return (
            pokemon.front_sprite_anim
        )

    return (
        pokemon.front_sprite
    )

def draw_enemy_ai_debug_line(
    text,
    y,
    x=8
):

    app.font0.draw_text(
        app.screen,
        str(
            text
        ),
        x,
        y
    )

def get_enemy_ai_debug_total_pages(
    analysis
):

    if not isinstance(
        analysis,
        dict
    ):

        return 2

    move_count = len(
        analysis.get(
            "move_choices",
            []
        )
    )

    switch_candidate_count = len(
        analysis.get(
            "switch_candidates",
            []
        )
    )

    return max(
        2,
        2
        + switch_candidate_count
        * 2
        + move_count
    )

def get_enemy_ai_debug_yes_no(
    condition
):

    if condition:

        return "Y"

    return "N"



def get_enemy_ai_debug_candidate_reason(
    candidate
):

    if not candidate.get(
        "eligible",
        False
    ):

        evaluation = (
            candidate.get(
                "candidate_evaluation",
                {}
            )
        )

        if evaluation.get(
            "guaranteed_ko",
            False
        ):

            return (
                "REJECTED: PLAYER GUARANTEES KO"
            )

        if (
            evaluation.get(
                "expected_hp_after",
                0.0
            )
            <= 0.0
        ):

            return (
                "REJECTED: EXPECTED TO FAINT"
            )

        return (
            "REJECTED: NO SWITCH ROUTE"
        )

    if not candidate.get(
        "accepted",
        False
    ):

        return (
            "ELIGIBLE, BUT TOO FAR BELOW BEST"
        )

    return (
        "ACCEPTED FOR SWITCH LOTTERY"
    )

def draw_enemy_ai_debug_overview(
    analysis
):

    opponent_pokemon = (
        analysis[
            "opponent_pokemon"
        ]
    )

    player_pokemon = (
        analysis[
            "player_pokemon"
        ]
    )

    draw_enemy_ai_debug_line(
        "FINAL ACTION CHANCES",
        20
    )

    draw_enemy_ai_debug_line(
        (
            f"{opponent_pokemon.nickname.upper()[:10]} "
            f"VS "
            f"{player_pokemon.nickname.upper()[:10]}"
        ),
        31
    )

    current_y = 45

    for move_choice in analysis.get(
        "move_choices",
        []
    ):

        move = (
            move_choice[
                "move"
            ]
        )

        probability = (
            move_choice.get(
                "final_probability",
                0.0
            )
            * 100
        )

        draw_enemy_ai_debug_line(
            (
                f"{move_choice['index'] + 1} "
                f"{move.name.upper()[:12]:<12} "
                f"{probability:>5.1f}%"
            ),
            current_y
        )

        current_y += 12

    draw_enemy_ai_debug_line(
        (
            f"SWITCH "
            f"{analysis.get('switch_probability', 0.0) * 100:.1f}%"
        ),
        current_y + 2
    )

    current_y += 16

    for candidate in analysis.get(
        "switch_candidates",
        []
    ):

        probability = (
            candidate.get(
                "final_probability",
                0.0
            )
            * 100
        )

        if probability <= 0.0:

            continue

        draw_enemy_ai_debug_line(
            (
                f">{candidate['pokemon'].nickname.upper()[:11]:<11} "
                f"{probability:>5.1f}%"
            ),
            current_y
        )

        current_y += 11

def draw_enemy_ai_debug_move(
    analysis,
    move_index
):

    move_choices = (
        analysis.get(
            "move_choices",
            []
        )
    )

    if not (
        0
        <= move_index
        < len(
            move_choices
        )
    ):

        return

    move_choice = (
        move_choices[
            move_index
        ]
    )

    move = (
        move_choice[
            "move"
        ]
    )

    evaluation = (
        move_choice[
            "evaluation"
        ]
    )

    weight = (
        move_choice.get(
            "weight",
            0.0
        )
    )

    damage_percent = (
        evaluation.get(
            "estimated_percent",
            evaluation.get(
                "expected_percent",
                0.0
            )
        )
    )

    stat_effect_score = (
        evaluation.get(
            "stat_effect_score",
            0.0
        )
    )

    final_probability = (
        move_choice.get(
            "final_probability",
            0.0
        )
        * 100
    )

    move_chance = (
        1.0
        - analysis.get(
            "switch_probability",
            0.0
        )
    )

    selectable_move_choices = [
        choice
        for choice
        in move_choices
        if not choice.get(
            "removed_by_ko_filter",
            False
        )
    ]

    total_selectable_weight = sum(
        choice.get(
            "weight",
            0.0
        )
        for choice
        in selectable_move_choices
    )

    if total_selectable_weight <= 0.0:

        conditional_probability = 0.0

    else:

        conditional_probability = (
            weight
            / total_selectable_weight
        )

    draw_enemy_ai_debug_line(
        (
            f"MOVE {move_index + 1}/"
            f"{len(move_choices)}"
        ),
        20
    )

    draw_enemy_ai_debug_line(
        move.name.upper()[
            :18
        ],
        32
    )

    if (
        move_choice.get(
            "removed_by_ko_filter",
            False
        )
    ):

        draw_enemy_ai_debug_line(
            (
                f"{damage_percent:.1f} DAMAGE "
                f"{stat_effect_score:+.1f} EFFECT"
            ),
            47
        )

        draw_enemy_ai_debug_line(
            (
                f"= {weight:.1f} SCORE"
            ),
            59
        )

        if not evaluation.get(
            "maximum_roll_ko",
            False
        ):

            reason_text = (
                "REMOVED: ANOTHER MOVE CAN KO"
            )

        else:

            reason_text = (
                "REMOVED: LOWER KO ACCURACY"
            )

        draw_enemy_ai_debug_line(
            reason_text,
            78
        )

        draw_enemy_ai_debug_line(
            "FINAL CHANCE 0.0%",
            94
        )

        return

    if (
        evaluation.get(
            "maximum_roll_ko",
            False
        )
    ):

        accuracy = (
            evaluation.get(
                "accuracy",
                0
            )
        )

        draw_enemy_ai_debug_line(
            "MAX-ROLL KO: YES",
            47
        )

        draw_enemy_ai_debug_line(
            (
                f"200 KO BONUS + {accuracy} ACC"
            ),
            59
        )

        draw_enemy_ai_debug_line(
            (
                f"= {weight:.1f} SCORE"
            ),
            71
        )

    else:

        effect_operator = (
            "+"
            if stat_effect_score
            >= 0.0
            else
            "-"
        )

        draw_enemy_ai_debug_line(
            (
                f"{damage_percent:.1f} DAMAGE"
            ),
            47
        )

        draw_enemy_ai_debug_line(
            (
                f"{effect_operator} "
                f"{abs(stat_effect_score):.1f} EFFECT"
            ),
            59
        )

        draw_enemy_ai_debug_line(
            (
                f"= {weight:.1f} SCORE"
            ),
            71
        )

    draw_enemy_ai_debug_line(
        (
            f"{weight:.1f} / "
            f"{total_selectable_weight:.1f}"
        ),
        87
    )

    draw_enemy_ai_debug_line(
        (
            f"= {conditional_probability * 100:.1f}% "
            f"MOVE WEIGHT"
        ),
        99
    )

    draw_enemy_ai_debug_line(
        (
            f"{conditional_probability * 100:.1f}% "
            f"X {move_chance * 100:.1f}%"
        ),
        115
    )

    draw_enemy_ai_debug_line(
        (
            f"= {final_probability:.1f}% CHANCE"
        ),
        129
    )

def draw_enemy_ai_debug_switch_summary(
    analysis
):

    active_threat = (
        analysis.get(
            "active_player_threat_evaluation",
            {}
        )
    )

    active_damage = (
        analysis.get(
            "active_best_damage_evaluation",
            {}
        )
    )

    player_max_roll_ko = bool(
        active_threat.get(
            "possible_ko",
            False
        )
    )

    player_guaranteed_ko = bool(
        active_threat.get(
            "guaranteed_ko",
            False
        )
    )

    my_best_damage = (
        active_damage.get(
            "expected_percent",
            0.0
        )
    )

    my_damage_below_15 = (
        my_best_damage
        < 15.0
    )

    my_max_roll_ko = bool(
        active_damage.get(
            "possible_ko",
            False
        )
    )

    switched_last_turn = bool(
        analysis.get(
            "switched_last_turn",
            False
        )
    )

    best_switch_weight = (
        analysis.get(
            "best_switch_weight",
            0.0
        )
    )

    best_move_weight = (
        analysis.get(
            "best_move_weight",
            0.0
        )
    )

    required_switch_weight = (
        best_move_weight
        + 15.0
    )

    score_gate_passed = (
        best_switch_weight
        >= required_switch_weight
    )

    #
    # Running switch-percentage calculation.
    #

    base_probability = 5.0

    after_player_max_roll = (
        base_probability
    )

    if player_max_roll_ko:

        after_player_max_roll += 10.0

    after_player_guaranteed = (
        after_player_max_roll
    )

    if player_guaranteed_ko:

        after_player_guaranteed += 10.0

    after_weak_damage = (
        after_player_guaranteed
    )

    if my_damage_below_15:

        after_weak_damage += 5.0

    if my_max_roll_ko:

        own_ko_multiplier = 0.25

    else:

        own_ko_multiplier = 1.0

    raw_switch_probability = (
        after_weak_damage
        * own_ko_multiplier
    )

    raw_switch_probability = max(
        0.0,
        min(
            25.0,
            raw_switch_probability
        )
    )

    final_switch_probability = (
        analysis.get(
            "switch_probability",
            0.0
        )
        * 100
    )

    #
    # Eleven content rows:
    #
    # 1. Title
    # 2. Base
    # 3. Player max-roll condition
    # 4. Result after max-roll condition
    # 5. Player guaranteed condition
    # 6. Result after guaranteed condition
    # 7. Weak-damage condition
    # 8. Result after weak-damage condition
    # 9. Own KO multiplier
    # 10. Raw probability
    # 11. Final gate/result
    #

    row_y = (
        19,
        30,
        41,
        52,
        63,
        74,
        85,
        96,
        107,
        118,
        129
    )

    label_width = 21

    draw_enemy_ai_debug_line(
        "SHOULD I SWITCH?",
        row_y[
            0
        ]
    )

    draw_enemy_ai_debug_line(
        (
            f"{'BASE CHANCE':<{label_width}}"
            f"{base_probability:>5.1f}%"
        ),
        row_y[
            1
        ]
    )

    draw_enemy_ai_debug_line(
        (
            f"{'PLAYER MAX-ROLL KO':<{label_width}}"
            f"{get_enemy_ai_debug_yes_no(player_max_roll_ko):>5}"
        ),
        row_y[
            2
        ]
    )

    if player_max_roll_ko:

        max_roll_change_text = (
            "+10.0%"
        )

    else:

        max_roll_change_text = (
            "NO CHANGE"
        )

    draw_enemy_ai_debug_line(
        (
            f"{max_roll_change_text:<13}"
            f"= {after_player_max_roll:>5.1f}%"
        ),
        row_y[
            3
        ],
        x=14
    )

    draw_enemy_ai_debug_line(
        (
            f"{'PLAYER GUARANTEED KO':<{label_width}}"
            f"{get_enemy_ai_debug_yes_no(player_guaranteed_ko):>5}"
        ),
        row_y[
            4
        ]
    )

    if player_guaranteed_ko:

        guaranteed_change_text = (
            "+10.0%"
        )

    else:

        guaranteed_change_text = (
            "NO CHANGE"
        )

    draw_enemy_ai_debug_line(
        (
            f"{guaranteed_change_text:<13}"
            f"= {after_player_guaranteed:>5.1f}%"
        ),
        row_y[
            5
        ],
        x=14
    )

    draw_enemy_ai_debug_line(
        (
            f"{'MY DAMAGE BELOW 15':<{label_width}}"
            f"{get_enemy_ai_debug_yes_no(my_damage_below_15):>5}"
        ),
        row_y[
            6
        ]
    )

    if my_damage_below_15:

        weak_damage_change_text = (
            "+5.0%"
        )

    else:

        weak_damage_change_text = (
            "NO CHANGE"
        )

    draw_enemy_ai_debug_line(
        (
            f"{weak_damage_change_text:<13}"
            f"= {after_weak_damage:>5.1f}%"
        ),
        row_y[
            7
        ],
        x=14
    )

    if my_max_roll_ko:

        own_ko_text = (
            f"Y  X{own_ko_multiplier:.2f}"
        )

    else:

        own_ko_text = (
            "N  NO CHANGE"
        )

    draw_enemy_ai_debug_line(
        (
            f"{'MY MAX-ROLL KO':<{label_width}}"
            f"{own_ko_text:>5}"
        ),
        row_y[
            8
        ]
    )

    draw_enemy_ai_debug_line(
        (
            f"{after_weak_damage:.1f}% "
            f"X {own_ko_multiplier:.2f} "
            f"= {raw_switch_probability:.1f}%"
        ),
        row_y[
            9
        ],
        x=14
    )

    if switched_last_turn:

        final_text = (
            "FINAL: N  SWITCH COOLDOWN"
        )

    elif not score_gate_passed:

        final_text = (
            "FINAL: N  SCORE TOO LOW"
        )

    elif final_switch_probability <= 0.0:

        final_text = (
            "FINAL: N  NO CANDIDATE"
        )

    else:

        final_text = (
            f"FINAL SWITCH "
            f"{final_switch_probability:.1f}%"
        )

    draw_enemy_ai_debug_line(
        final_text,
        row_y[
            10
        ]
    )

def draw_enemy_ai_debug_candidate(
    analysis,
    candidate_index
):

    candidates = (
        analysis.get(
            "switch_candidates",
            []
        )
    )

    if not (
        0
        <= candidate_index
        < len(
            candidates
        )
    ):

        return

    candidate = (
        candidates[
            candidate_index
        ]
    )

    pokemon = (
        candidate[
            "pokemon"
        ]
    )

    evaluation = (
        candidate.get(
            "candidate_evaluation",
            {}
        )
    )

    candidate_damage = (
        evaluation.get(
            "expected_damage_percent",
            0.0
        )
    )

    incoming_damage = (
        evaluation.get(
            "expected_incoming_percent",
            0.0
        )
    )

    remaining_hp = (
        evaluation.get(
            "remaining_hp_percent",
            0.0
        )
    )

    expected_hp_after = (
        evaluation.get(
            "expected_hp_after",
            0.0
        )
    )

    defensive_improvement = (
        candidate.get(
            "defensive_improvement",
            0.0
        )
    )

    active_damage = (
        analysis.get(
            "active_best_damage_evaluation",
            {}
        ).get(
            "expected_percent",
            0.0
        )
    )

    active_incoming = (
        analysis.get(
            "active_player_threat_evaluation",
            {}
        ).get(
            "expected_percent",
            0.0
        )
    )

    candidate_survives = (
        expected_hp_after
        > 0.0
    )

    candidate_is_faster = (
        evaluation.get(
            "candidate_speed",
            0
        )
        >
        evaluation.get(
            "player_speed",
            0
        )
    )

    candidate_damage_is_high = (
        candidate_damage
        >= 35.0
    )

    active_damage_is_low = (
        active_damage
        < 15.0
    )

    defensive_improvement_is_high = (
        defensive_improvement
        >= 15.0
    )

    if active_incoming <= 0.0:

        defensive_ratio = 0.0
        defensive_ratio_passed = False

    else:

        defensive_ratio = (
            incoming_damage
            / active_incoming
        )

        defensive_ratio_passed = (
            defensive_ratio
            <= 0.60
        )

    offensive_route = bool(
        candidate.get(
            "offensive_route",
            False
        )
    )

    defensive_route = bool(
        candidate.get(
            "defensive_route",
            False
        )
    )

    row_y = (
        19,
        30,
        41,
        52,
        63,
        74,
        85,
        96,
        107,
        118,
        129
    )

    draw_enemy_ai_debug_line(
        (
            f"SWITCH {candidate_index + 1}/"
            f"{len(candidates)} "
            f"{pokemon.nickname.upper()[:10]}"
        ),
        row_y[
            0
        ]
    )

    draw_enemy_ai_debug_line(
        (
            f"HP {remaining_hp:.1f} "
            f"- IN {incoming_damage:.1f} "
            f"= {expected_hp_after:.1f}"
        ),
        row_y[
            1
        ]
    )

    draw_enemy_ai_debug_line(
        (
            f"{'SURVIVES':<20}"
            f"{get_enemy_ai_debug_yes_no(candidate_survives):>5}"
        ),
        row_y[
            2
        ]
    )

    draw_enemy_ai_debug_line(
        "OFFENSIVE ROUTE",
        row_y[
            3
        ]
    )

    draw_enemy_ai_debug_line(
        (
            f"{'FASTER NEXT TURN':<20}"
            f"{get_enemy_ai_debug_yes_no(candidate_is_faster):>5}"
        ),
        row_y[
            4
        ],
        x=14
    )

    draw_enemy_ai_debug_line(
        (
            f"{'DAMAGE AT LEAST 35':<20}"
            f"{get_enemy_ai_debug_yes_no(candidate_damage_is_high):>5}"
        ),
        row_y[
            5
        ],
        x=14
    )

    draw_enemy_ai_debug_line(
        (
            f"{'OFFENSIVE PASSES':<20}"
            f"{get_enemy_ai_debug_yes_no(offensive_route):>5}"
        ),
        row_y[
            6
        ]
    )

    draw_enemy_ai_debug_line(
        "DEFENSIVE ROUTE",
        row_y[
            7
        ]
    )

    draw_enemy_ai_debug_line(
        (
            f"{'MY DAMAGE BELOW 15':<20}"
            f"{get_enemy_ai_debug_yes_no(active_damage_is_low):>5}"
        ),
        row_y[
            8
        ],
        x=14
    )

    draw_enemy_ai_debug_line(
        (
            f"{'IMPROVEMENT AT LEAST 15':<20}"
            f"{get_enemy_ai_debug_yes_no(defensive_improvement_is_high):>5}"
        ),
        row_y[
            9
        ],
        x=14
    )

    draw_enemy_ai_debug_line(
        (
            f"RATIO {defensive_ratio:.2f} <=.60 "
            f"{get_enemy_ai_debug_yes_no(defensive_ratio_passed)} "
            f"PASS {get_enemy_ai_debug_yes_no(defensive_route)}"
        ),
        row_y[
            10
        ]
    )

def draw_enemy_ai_debug_candidate_score(
    analysis,
    candidate_index
):

    candidates = (
        analysis.get(
            "switch_candidates",
            []
        )
    )

    if not (
        0
        <= candidate_index
        < len(
            candidates
        )
    ):

        return

    candidate = (
        candidates[
            candidate_index
        ]
    )

    pokemon = (
        candidate[
            "pokemon"
        ]
    )

    evaluation = (
        candidate.get(
            "candidate_evaluation",
            {}
        )
    )

    candidate_damage = (
        evaluation.get(
            "expected_damage_percent",
            0.0
        )
    )

    remaining_hp = (
        evaluation.get(
            "remaining_hp_percent",
            0.0
        )
    )

    expected_hp_after = max(
        0.0,
        evaluation.get(
            "expected_hp_after",
            0.0
        )
    )

    defensive_improvement = (
        candidate.get(
            "defensive_improvement",
            0.0
        )
    )

    offensive_bonus = (
        12.0
        if candidate.get(
            "offensive_route",
            False
        )
        else
        0.0
    )

    defensive_bonus = (
        defensive_improvement
        * 0.75
        if candidate.get(
            "defensive_route",
            False
        )
        else
        0.0
    )

    hp_after_score = (
        expected_hp_after
        * 0.50
    )

    remaining_hp_score = (
        remaining_hp
        * 0.10
    )

    switching_cost = 12.0

    calculated_weight = (
        candidate_damage
        + hp_after_score
        + remaining_hp_score
        + offensive_bonus
        + defensive_bonus
        - switching_cost
    )

    row_y = (
        19,
        30,
        41,
        52,
        63,
        74,
        85,
        96,
        107,
        118,
        129
    )

    draw_enemy_ai_debug_line(
        (
            f"{pokemon.nickname.upper()[:10]} "
            "SWITCH SCORE"
        ),
        row_y[
            0
        ]
    )

    draw_enemy_ai_debug_line(
        (
            f"{candidate_damage:.1f} DAMAGE"
        ),
        row_y[
            1
        ]
    )

    draw_enemy_ai_debug_line(
        (
            f"+ {expected_hp_after:.1f} X .50"
        ),
        row_y[
            2
        ]
    )

    draw_enemy_ai_debug_line(
        (
            f"= +{hp_after_score:.1f} HP AFTER"
        ),
        row_y[
            3
        ],
        x=14
    )

    draw_enemy_ai_debug_line(
        (
            f"+ {remaining_hp:.1f} X .10"
        ),
        row_y[
            4
        ]
    )

    draw_enemy_ai_debug_line(
        (
            f"= +{remaining_hp_score:.1f} HP"
        ),
        row_y[
            5
        ],
        x=14
    )

    draw_enemy_ai_debug_line(
        (
            f"+ {offensive_bonus:.1f} OFF BONUS"
        ),
        row_y[
            6
        ]
    )

    draw_enemy_ai_debug_line(
        (
            f"+ {defensive_bonus:.1f} DEF BONUS"
        ),
        row_y[
            7
        ]
    )

    draw_enemy_ai_debug_line(
        (
            f"- {switching_cost:.1f} SWITCH COST"
        ),
        row_y[
            8
        ]
    )

    if candidate.get(
        "eligible",
        False
    ):

        result_text = (
            f"= {calculated_weight:.1f} WEIGHT"
        )

    else:

        result_text = (
            get_enemy_ai_debug_candidate_reason(
                candidate
            )
        )

    draw_enemy_ai_debug_line(
        result_text,
        row_y[
            9
        ]
    )

    draw_enemy_ai_debug_line(
        (
            f"FINAL CHANCE "
            f"{candidate.get('final_probability', 0.0) * 100:.1f}%"
        ),
        row_y[
            10
        ]
    )

def draw_enemy_ai_debug_popup():

    if not getattr(
        app,
        "BATTLE_AI_DEBUG_visible",
        False
    ):

        return

    analysis = getattr(
        app,
        "BATTLE_AI_DEBUG_analysis",
        None
    )

    if not isinstance(
        analysis,
        dict
    ):

        return

    panel_rect = pygame.Rect(
        4,
        4,
        232,
        152
    )

    pygame.draw.rect(
        app.screen,
        COLOR_WHITE,
        panel_rect
    )

    pygame.draw.rect(
        app.screen,
        COLOR_BLACK,
        panel_rect,
        1
    )

    total_pages = (
        get_enemy_ai_debug_total_pages(
            analysis
        )
    )

    page = (
        app.BATTLE_AI_DEBUG_page
        % total_pages
    )

    draw_enemy_ai_debug_line(
        (
            f"AI PAGE "
            f"{page + 1}/"
            f"{total_pages}"
        ),
        7
    )

    switch_candidates = (
        analysis.get(
            "switch_candidates",
            []
        )
    )

    move_choices = (
        analysis.get(
            "move_choices",
            []
        )
    )

    switch_page_count = (
        len(
            switch_candidates
        )
        * 2
    )

    #
    # Page 1:
    # Final action chances.
    #

    if page == 0:

        draw_enemy_ai_debug_overview(
            analysis
        )

    #
    # Page 2:
    # Overall switch-probability calculation.
    #

    elif page == 1:

        draw_enemy_ai_debug_switch_summary(
            analysis
        )

    #
    # The next two pages belong to each reserve Pokemon:
    #
    # - route requirements;
    # - switch-weight calculation.
    #

    elif (
        page
        <
        2
        + switch_page_count
    ):

        switch_page_index = (
            page
            - 2
        )

        candidate_index = (
            switch_page_index
            // 2
        )

        candidate_subpage = (
            switch_page_index
            % 2
        )

        if candidate_subpage == 0:

            draw_enemy_ai_debug_candidate(
                analysis,
                candidate_index
            )

        else:

            draw_enemy_ai_debug_candidate_score(
                analysis,
                candidate_index
            )

    #
    # After all switch pages, each learned move receives one full
    # calculation page.
    #

    else:

        move_index = (
            page
            - 2
            - switch_page_count
        )

        if (
            0
            <= move_index
            < len(
                move_choices
            )
        ):

            draw_enemy_ai_debug_move(
                analysis,
                move_index
            )

    draw_enemy_ai_debug_line(
        get_enemy_ai_debug_input_text(),
        142
    )

def get_enemy_ai_debug_input_text():

    if using_controller_labels():

        return (
            "X PREV   Y NEXT   X+Y CLOSE"
        )

    return (
        "C PREV   V NEXT   C+V CLOSE"
    )


def draw_BATTLE_DETAILS():

    app.screen.fill(
        COLOR_WHITE
    )

    side = (
        app.BATTLE_DETAILS_side
    )

    team = (
        get_battle_side_team(
            side
        )
    )

    pokemon_index = (
        app.BATTLE_DETAILS_pokemon_index
    )

    pokemon = None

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

    app.font0.draw_text(
        app.screen,
        "BATTLE DETAILS",
        8,
        5
    )

    if pokemon is not None:

        app.font0.draw_text(
            app.screen,
            pokemon.nickname,
            130,
            5
        )

    pygame.draw.line(
        app.screen,
        COLOR_BLACK,
        (
            0,
            20
        ),
        (
            W_SCREEN_LOGICAL,
            20
        )
    )

    lines = (
        app.BATTLE_DETAILS_lines
        or []
    )

    visible_count = (
        app.BATTLE_DETAILS_visible_count
    )

    maximum_index = max(
        0,
        len(
            lines
        ) - 1
    )

    app.BATTLE_DETAILS_index = max(
        0,
        min(
            app.BATTLE_DETAILS_index,
            maximum_index
        )
    )

    maximum_scroll = max(
        0,
        len(
            lines
        )
        - visible_count
    )

    app.BATTLE_DETAILS_scroll = max(
        0,
        min(
            app.BATTLE_DETAILS_scroll,
            maximum_scroll
        )
    )

    visible_start = (
        app.BATTLE_DETAILS_scroll
    )

    visible_end = min(
        len(
            lines
        ),
        visible_start
        + visible_count
    )

    for visible_row, line_index in enumerate(
        range(
            visible_start,
            visible_end
        )
    ):

        y = (
            29
            + visible_row
            * 15
        )

        if (
            line_index
            == app.BATTLE_DETAILS_index
        ):

            app.screen.blit(
                cursor,
                (
                    5,
                    y
                )
            )

        app.font0.draw_text(
            app.screen,
            lines[
                line_index
            ],
            18,
            y
        )

    if len(
        lines
    ) > visible_count:

        app.font0.draw_text(
            app.screen,
            (
                f"{app.BATTLE_DETAILS_index + 1}"
                f"/{len(lines)}"
            ),
            185,
            132
        )

    cancel_hint = (
        get_input_hint(
            INPUT_CANCEL,
            "BACK"
        )
    )

    app.font0.draw_text(
        app.screen,
        cancel_hint,
        170,
        146
    )

def draw_BATTLE_STAT_CHANGE_TEXT():

    draw_resolved_battlefield()

    draw_battle_text()

    if (
        app.BATTLE_text_complete
        and
        should_draw_flashing_cursor()
    ):

        app.screen.blit(
            cursor,
            (
                227,
                143
            )
        )


def draw_BATTLE_RESULT_TEXT():

    draw_resolved_battlefield()

    draw_battle_text()

    if (
        app.BATTLE_text_complete
        and
        should_draw_flashing_cursor()
    ):

        app.screen.blit(
            cursor,
            (
                227,
                143
            )
        )

def draw_resolved_battlefield():

    draw_battle_background()

    player_pokemon = (
        get_active_player_pokemon()
    )

    opponent_pokemon = (
        get_active_opponent_pokemon()
    )

    player_visible = True
    opponent_visible = True

    if (
        app.state
        == BATTLE_DAMAGE
    ):

        target_side = (
            app.BATTLE_damage_target_side
        )

        if (
            target_side
            == TEXT_BATTLE_SIDE_0
        ):

            player_visible = (
                app.BATTLE_damage_blink_visible
            )

        elif (
            target_side
            == TEXT_BATTLE_SIDE_1
        ):

            opponent_visible = (
                app.BATTLE_damage_blink_visible
            )

    if (
        player_pokemon is not None
        and
        player_visible
    ):

        app.screen.blit(
            player_pokemon.back_sprite,
            (
                X_BATTLE_INTRO_PLAYER_POKEMON
                + app.BATTLE_player_offset_x,
                Y_BATTLE_INTRO_PLAYER_POKEMON_END
                + app.BATTLE_player_offset_y
            )
        )

    if (
        opponent_pokemon is not None
        and
        opponent_visible
    ):

        if app.option_pkmn_animation:

            opponent_sprite = (
                opponent_pokemon.front_sprite_anim
            )

        else:

            opponent_sprite = (
                opponent_pokemon.front_sprite
            )

        app.screen.blit(
            opponent_sprite,
            (
                X_BATTLE_INTRO_OPPONENT_POKEMON
                + app.BATTLE_opponent_offset_x,
                Y_BATTLE_INTRO_OPPONENT_POKEMON
                + app.BATTLE_opponent_offset_y
            )
        )

    draw_battle_hud()

    if battle_frame is not None:

        app.screen.blit(
            battle_frame,
            (
                0,
                H_SCREEN_LOGICAL
                - H_BATTLE_FRAME
            )
        )

    if (
        app.BATTLE_flash_alpha
        > 0
    ):

        flash_surface = (
            pygame.Surface(
                (
                    W_SCREEN_LOGICAL,
                    H_SCREEN_LOGICAL
                )
            )
        )

        flash_surface.fill(
            app.BATTLE_flash_color
        )

        flash_surface.set_alpha(
            app.BATTLE_flash_alpha
        )

        app.screen.blit(
            flash_surface,
            (
                0,
                0
            )
        )

def draw_battle_switch_opponent_pokemon():

    opponent_pokemon = (
        get_active_opponent_pokemon()
    )

    if opponent_pokemon is None:

        return

    if app.option_pkmn_animation:

        opponent_sprite = (
            opponent_pokemon.front_sprite_anim
        )

    else:

        opponent_sprite = (
            opponent_pokemon.front_sprite
        )

    phase = (
        app.BATTLE_switch_phase
    )

    scale = max(
        0.05,
        min(
            1.0,
            app.BATTLE_switch_opponent_pokemon_scale
        )
    )

    scaled_size = max(
        1,
        int(
            64
            * scale
        )
    )

    scaled_sprite = (
        pygame.transform.scale(
            opponent_sprite,
            (
                scaled_size,
                scaled_size
            )
        )
    )

    scaled_sprite.set_alpha(
        app.BATTLE_switch_opponent_pokemon_alpha
    )

    ball_center_x = (
        X_BATTLE_SWITCH_OPPONENT_BALL
        + NUM_POKEBALL_SPRITE_SIZE
        / 2
    )

    ball_center_y = (
        app.BATTLE_switch_opponent_ball_y
        + NUM_POKEBALL_SPRITE_SIZE
        / 2
    )

    final_center_x = (
        X_BATTLE_INTRO_OPPONENT_POKEMON
        + 32
    )

    final_center_y = (
        Y_BATTLE_INTRO_OPPONENT_POKEMON
        + 32
    )

    if (
        phase
        == "OPPONENT_RECALL_OPEN"
    ):

        pokemon_center_x = (
            final_center_x
        )

        pokemon_center_y = (
            final_center_y
        )

    elif (
        phase
        == "OPPONENT_RECALL"
    ):

        recall_progress = (
            1.0
            - scale
        )

        pokemon_center_x = (
            final_center_x
            +
            (
                ball_center_x
                - final_center_x
            )
            * recall_progress
        )

        pokemon_center_y = (
            final_center_y
            +
            (
                ball_center_y
                - final_center_y
            )
            * recall_progress
        )

    elif (
        phase
        == "OPPONENT_REVEAL"
    ):

        reveal_progress = (
            scale
        )

        pokemon_center_x = (
            ball_center_x
            +
            (
                final_center_x
                - ball_center_x
            )
            * reveal_progress
        )

        pokemon_center_y = (
            ball_center_y
            +
            (
                final_center_y
                - ball_center_y
            )
            * reveal_progress
        )

    else:

        pokemon_center_x = (
            final_center_x
        )

        pokemon_center_y = (
            final_center_y
        )

    sprite_x = int(
        pokemon_center_x
        - scaled_size
        / 2
    )

    sprite_y = int(
        pokemon_center_y
        - scaled_size
        / 2
    )

    app.screen.blit(
        scaled_sprite,
        (
            sprite_x,
            sprite_y
        )
    )

def draw_battle_hud():

    load_battle_hud()

    player_pokemon = (
        get_active_player_pokemon()
    )

    opponent_pokemon = (
        get_active_opponent_pokemon()
    )

    if player_pokemon is not None:

        if (
            app.BATTLE_displayed_player_hp
            < 0
            or
            app.BATTLE_displayed_player_hp
            > player_pokemon.hp_max
        ):

            app.BATTLE_displayed_player_hp = (
                player_pokemon.hp_current
            )

    if opponent_pokemon is not None:

        if (
            app.BATTLE_displayed_opponent_hp
            < 0
            or
            app.BATTLE_displayed_opponent_hp
            > opponent_pokemon.hp_max
        ):

            app.BATTLE_displayed_opponent_hp = (
                opponent_pokemon.hp_current
            )

    #
    # Player HP box.
    #

    if (
        player_pokemon is not None
        and
        battle_player_hp_box
        is not None
    ):

        app.screen.blit(
            battle_player_hp_box,
            (
                127,
                74
            )
        )

        player_name = (
            f"{player_pokemon.nickname}"
            f"{player_pokemon.gender}"
        )

        battle_hp_font.draw_text(
            app.screen,
            player_name,
            142,
            79
        )

        battle_hp_font.draw_text(
            app.screen,
            str(
                player_pokemon.level
            ),
            207,
            79
        )

        hp_text = (
            f"{app.BATTLE_displayed_player_hp}"
            f"/"
            f"{player_pokemon.hp_max}"
        )

        hp_text_width = (
            len(
                hp_text
            )
            * battle_hp_font.spacing
        )

        battle_hp_font.draw_text(
            app.screen,
            hp_text,
            221
            - hp_text_width,
            97
        )

        draw_battle_hp_fill(
            pokemon=player_pokemon,
            displayed_hp=(
                app.BATTLE_displayed_player_hp
            ),
            x=174,
            y=91
        )

        draw_battle_status_sprite(
            pokemon=player_pokemon,
            displayed_hp=(
                app.BATTLE_displayed_player_hp
            ),
            x=X_BATTLE_PLAYER_STATUS,
            y=Y_BATTLE_PLAYER_STATUS
        )

    #
    # Opponent HP box.
    #

    if (
        opponent_pokemon is not None
        and
        battle_opponent_hp_box
        is not None
    ):

        app.screen.blit(
            battle_opponent_hp_box,
            (
                13,
                16
            )
        )

        opponent_name = (
            f"{opponent_pokemon.nickname}"
            f"{opponent_pokemon.gender}"
        )

        battle_hp_font.draw_text(
            app.screen,
            opponent_name,
            20,
            21
        )

        battle_hp_font.draw_text(
            app.screen,
            str(
                opponent_pokemon.level
            ),
            85,
            21
        )

        draw_battle_hp_fill(
            pokemon=opponent_pokemon,
            displayed_hp=(
                app.BATTLE_displayed_opponent_hp
            ),
            x=52,
            y=33
        )

        draw_battle_status_sprite(
            pokemon=opponent_pokemon,
            displayed_hp=(
                app.BATTLE_displayed_opponent_hp
            ),
            x=X_BATTLE_OPPONENT_STATUS,
            y=Y_BATTLE_OPPONENT_STATUS
        )

def draw_BATTLE_SWITCH():

    draw_battle_background()

    player_pokemon = (
        get_active_player_pokemon()
    )

    opponent_pokemon = (
        get_active_opponent_pokemon()
    )

    if player_pokemon is not None:

        app.screen.blit(
            player_pokemon.back_sprite,
            (
                X_BATTLE_INTRO_PLAYER_POKEMON
                + app.BATTLE_player_offset_x,
                Y_BATTLE_INTRO_PLAYER_POKEMON_END
                + app.BATTLE_player_offset_y
            )
        )

    opponent_switching = (
        app.BATTLE_switch_side
        == TEXT_BATTLE_SIDE_1
    )

    if opponent_switching:

        draw_battle_switch_opponent_pokemon()

    elif opponent_pokemon is not None:

        if app.option_pkmn_animation:

            opponent_sprite = (
                opponent_pokemon.front_sprite_anim
            )

        else:

            opponent_sprite = (
                opponent_pokemon.front_sprite
            )

        app.screen.blit(
            opponent_sprite,
            (
                X_BATTLE_INTRO_OPPONENT_POKEMON,
                Y_BATTLE_INTRO_OPPONENT_POKEMON
            )
        )

    if (
        opponent_switching
        and
        app.BATTLE_switch_opponent_ball_visible
    ):

        opponent_pokeball = (
            get_pokeball_sprite(
                app.BATTLE_switch_opponent_ball_row
            )
        )

        if opponent_pokeball is not None:

            app.screen.blit(
                opponent_pokeball,
                (
                    X_BATTLE_SWITCH_OPPONENT_BALL,
                    int(
                        app.BATTLE_switch_opponent_ball_y
                    )
                )
            )

    draw_battle_hud()

    if battle_frame is not None:

        app.screen.blit(
            battle_frame,
            (
                0,
                H_SCREEN_LOGICAL
                - H_BATTLE_FRAME
            )
        )

    draw_battle_text()

    if (
        app.BATTLE_switch_phase
        == "READY"
        and
        app.BATTLE_text_complete
        and
        should_draw_flashing_cursor()
    ):

        app.screen.blit(
            cursor,
            (
                227,
                143
            )
        )

def draw_BATTLE_MOVE_TEXT():

    draw_resolved_battlefield()

    draw_battle_text()

    if (
        app.BATTLE_text_complete
        and
        should_draw_flashing_cursor()
    ):

        app.screen.blit(
            cursor,
            (
                227,
                143
            )
        )

def draw_BATTLE_MOVE_ANIMATION():

    draw_resolved_battlefield()

    event = (
        app.BATTLE_current_event
    )

    if (
        isinstance(
            event,
            dict
        )
        and
        event.get(
            "animation"
        )
        in (
            "BUFF",
            "DEBUFF"
        )
    ):

        draw_battle_buff_animation(
            event
        )

    draw_battle_text()

def draw_BATTLE_DAMAGE():

    draw_resolved_battlefield()

    draw_battle_text()


def draw_BATTLE_FAINT():

    draw_resolved_battlefield()

    draw_battle_text()

    if (
        app.BATTLE_text_complete
        and
        should_draw_flashing_cursor()
    ):

        app.screen.blit(
            cursor,
            (
                227,
                143
            )
        )

def draw_BATTLE_FORCE_SWITCH():

    draw_resolved_battlefield()

    player_team = (
        app.player_team
        or []
    )

    popup_x = 8
    popup_y = 8
    popup_width = 224
    popup_height = 104

    pygame.draw.rect(
        app.screen,
        COLOR_WHITE,
        (
            popup_x,
            popup_y,
            popup_width,
            popup_height
        )
    )

    pygame.draw.rect(
        app.screen,
        COLOR_BLACK,
        (
            popup_x,
            popup_y,
            popup_width,
            popup_height
        ),
        1
    )

    app.font0.draw_text(
        app.screen,
        "SELECT POKEMON",
        16,
        14
    )

    replacement_indices = (
        get_battle_replacement_indices(
            TEXT_BATTLE_SIDE_0
        )
    )

    if len(
        replacement_indices
    ) == 0:

        app.font0.draw_text(
            app.screen,
            "NO POKEMON",
            16,
            38
        )

        return

    if (
        app.BATTLE_FORCE_SWITCH_index
        not in replacement_indices
    ):

        app.BATTLE_FORCE_SWITCH_index = (
            replacement_indices[
                0
            ]
        )

    for display_row, pokemon_index in enumerate(
        replacement_indices
    ):

        pokemon = (
            player_team[
                pokemon_index
            ]
        )

        pokemon_y = (
            31
            + display_row
            * 13
        )

        if (
            pokemon_index
            == app.BATTLE_FORCE_SWITCH_index
        ):

            app.screen.blit(
                cursor,
                (
                    12,
                    pokemon_y
                )
            )

        app.font0.draw_text(
            app.screen,
            pokemon.nickname,
            25,
            pokemon_y
        )

        app.font0.draw_text(
            app.screen,
            (
                f"{pokemon.hp_current}"
                f"/{pokemon.hp_max}"
            ),
            100,
            pokemon_y
        )

    selected_pokemon = (
        player_team[
            app.BATTLE_FORCE_SWITCH_index
        ]
    )

    if app.option_pkmn_animation:

        selected_sprite = (
            selected_pokemon.front_sprite_anim
        )

    else:

        selected_sprite = (
            selected_pokemon.front_sprite
        )

    app.screen.blit(
        selected_sprite,
        (
            164,
            24
        )
    )

    if (
        app.BATTLE_FORCE_SWITCH_error
        is not None
    ):

        error_text = (
            app.BATTLE_FORCE_SWITCH_error
        )

        error_width = (
            len(
                error_text
            )
            * app.font0.spacing
            + 6
        )

        error_x = max(
            popup_x + 1,
            popup_x
            + popup_width
            - error_width
            - 3
        )

        pygame.draw.rect(
            app.screen,
            COLOR_WHITE,
            (
                error_x,
                95,
                error_width,
                15
            )
        )

        app.font0.draw_text(
            app.screen,
            error_text,
            error_x + 3,
            97
        )

def draw_BATTLE_WAITING_FOR_OPPONENT():

    draw_resolved_battlefield()

    app.font0.draw_text(
        app.screen,
        "WAITING FOR",
        X_BATTLE_TEXT,
        Y_BATTLE_TEXT
    )

    app.font0.draw_text(
        app.screen,
        "OPPONENT...",
        X_BATTLE_TEXT,
        (
            Y_BATTLE_TEXT
            + H_BATTLE_TEXT_LINE
        )
    )

def draw_BATTLE_AI_FORCE_SWITCH():

    draw_resolved_battlefield()

def draw_BATTLE_CALCULATOR_SELECT():

    old_row = (
        app.BATTLE_INFO_SELECT_row
    )

    old_column = (
        app.BATTLE_INFO_SELECT_column
    )

    app.BATTLE_INFO_SELECT_row = (
        app.BATTLE_CALCULATOR_SELECT_row
    )

    app.BATTLE_INFO_SELECT_column = (
        app.BATTLE_CALCULATOR_SELECT_column
    )

    draw_BATTLE_INFO_SELECT()

    app.BATTLE_INFO_SELECT_row = (
        old_row
    )

    app.BATTLE_INFO_SELECT_column = (
        old_column
    )

    pygame.draw.rect(
        app.screen,
        COLOR_WHITE,
        (
            0,
            129,
            W_SCREEN_LOGICAL,
            31
        )
    )

    pygame.draw.line(
        app.screen,
        COLOR_BLACK,
        (
            0,
            128
        ),
        (
            W_SCREEN_LOGICAL,
            128
        )
    )

    target = (
        app.BATTLE_CALCULATOR_SELECT_target
        or
        "POKEMON"
    )

    app.font0.draw_text(
        app.screen,
        (
            f"SELECT {target}"
        ),
        8,
        135
    )

def draw_battle_hp_fill(
    pokemon,
    displayed_hp,
    x,
    y
):

    if (
        pokemon is None
        or
        battle_hp_fill is None
    ):

        return

    if pokemon.hp_max <= 0:

        hp_ratio = 0.0

    else:

        hp_ratio = (
            displayed_hp
            / pokemon.hp_max
        )

    hp_ratio = max(
        0.0,
        min(
            1.0,
            hp_ratio
        )
    )

    fill_width = int(
        48
        * hp_ratio
    )

    if displayed_hp > 0:

        fill_width = max(
            1,
            fill_width
        )

    else:

        fill_width = 0

    if fill_width <= 0:

        return

    hp_surface = (
        pygame.transform.scale(
            battle_hp_fill,
            (
                fill_width,
                2
            )
        )
    )

    app.screen.blit(
        hp_surface,
        (
            x,
            y
        )
    )

def draw_BATTLE_OUTCOME_TEXT():

    draw_resolved_battlefield()

    draw_battle_text()

    if (
        app.BATTLE_text_complete
        and
        should_draw_flashing_cursor()
    ):

        app.screen.blit(
            cursor,
            (
                227,
                143
            )
        )


def draw_SPECIES_EDIT_preview(
    pokemon,
    species,
    x,
    y,
    selected
):

    cell_width = 75
    cell_height = 62

    if selected:

        pygame.draw.rect(
            app.screen,
            COLOR_BLACK,
            (
                x,
                y,
                cell_width,
                cell_height
            ),
            1
        )

    display_sprite = (
        get_display_sprite(
            pokemon
        )
    )

    app.screen.blit(
        display_sprite,
        (
            x + 6,
            y
        )
    )

    #
    # When sorting by a stat, show the value used for the sort.
    #
    # DEXNO and NAME do not need a value badge.
    #

    stat_sort = (
        app.SPECIES_EDIT_stat_sort
    )

    if stat_sort is not None:

        stat_value = (
            get_species_edit_stat_value(
                species,
                stat_sort
            )
        )

        stat_text = (
            f"{stat_sort} "
            f"{stat_value}"
        )

        stat_text_width = (
            len(
                stat_text
            )
            * app.font0.spacing
        )

        stat_plate_width = min(
            cell_width - 4,
            stat_text_width + 4
        )

        stat_plate_x = (
            x
            + cell_width
            - stat_plate_width
            - 2
        )

        pygame.draw.rect(
            app.screen,
            COLOR_WHITE,
            (
                stat_plate_x,
                y + 2,
                stat_plate_width,
                13
            )
        )

        app.font0.draw_text(
            app.screen,
            stat_text,
            stat_plate_x + 2,
            y + 3
        )

    name_text = (
        species.name
    )

    text_width = (
        len(
            name_text
        )
        * app.font0.spacing
    )

    nameplate_width = min(
        cell_width - 2,
        text_width + 4
    )

    nameplate_x = (
        x
        + (
            cell_width
            - nameplate_width
        )
        // 2
    )

    text_x = (
        nameplate_x + 2
    )

    nameplate_y = (
        y + 55
    )

    pygame.draw.rect(
        app.screen,
        COLOR_WHITE,
        (
            nameplate_x,
            nameplate_y,
            nameplate_width,
            15
        )
    )

    app.font0.draw_text(
        app.screen,
        name_text,
        text_x,
        y + 57
    )

def draw_BATTLE_INFO_pokemon_slot(
    pokemon,
    x,
    y,
    selected,
    active,
    concealed=False
):

    sprite_size = 64

    if selected:

        pygame.draw.rect(
            app.screen,
            COLOR_YELLOW,
            (
                x - 3,
                y - 3,
                sprite_size + 6,
                sprite_size + 6
            ),
            3
        )

    if concealed:

        pygame.draw.rect(
            app.screen,
            COLOR_WHITE,
            (
                x,
                y,
                sprite_size,
                sprite_size
            )
        )

        pygame.draw.rect(
            app.screen,
            COLOR_BLACK,
            (
                x,
                y,
                sprite_size,
                sprite_size
            ),
            1
        )

        app.font0.draw_text(
            app.screen,
            "?",
            x + 29,
            y + 25
        )

    elif pokemon is not None:

        sprite = (
            pokemon.front_sprite_anim
            if app.option_pkmn_animation
            else pokemon.front_sprite
        )

        app.screen.blit(
            sprite,
            (
                x,
                y
            )
        )

    else:

        pygame.draw.rect(
            app.screen,
            COLOR_WHITE,
            (
                x,
                y,
                sprite_size,
                sprite_size
            )
        )

        pygame.draw.rect(
            app.screen,
            COLOR_BLACK,
            (
                x,
                y,
                sprite_size,
                sprite_size
            ),
            1
        )

    if active:

        active_x = (
            x + 27
        )

        active_y = (
            y + 51
        )

        pygame.draw.rect(
            app.screen,
            COLOR_WHITE,
            (
                active_x - 2,
                active_y - 1,
                10,
                14
            )
        )

        app.font0.draw_text(
            app.screen,
            "A",
            active_x,
            active_y
        )

def draw_BATTLE_POKEMON_SELECT():

    draw_BATTLE_INTRO_POKEMON_APPEAR()

    player_team = (
        app.player_team
        or []
    )

    popup_x = 8
    popup_y = 8
    popup_width = 224
    popup_height = 104

    pygame.draw.rect(
        app.screen,
        COLOR_WHITE,
        (
            popup_x,
            popup_y,
            popup_width,
            popup_height
        )
    )

    pygame.draw.rect(
        app.screen,
        COLOR_BLACK,
        (
            popup_x,
            popup_y,
            popup_width,
            popup_height
        ),
        1
    )

    app.font0.draw_text(
        app.screen,
        "SELECT POKEMON",
        16,
        14
    )

    if len(
        player_team
    ) == 0:

        app.font0.draw_text(
            app.screen,
            "NO POKEMON",
            16,
            38
        )

        return

    app.BATTLE_POKEMON_SELECT_index = max(
        0,
        min(
            len(
                player_team
            ) - 1,
            app.BATTLE_POKEMON_SELECT_index
        )
    )

    for pokemon_index, pokemon in enumerate(
        player_team[:6]
    ):

        pokemon_y = (
            31
            + pokemon_index
            * 13
        )

        if (
            pokemon_index
            == app.BATTLE_POKEMON_SELECT_index
        ):

            app.screen.blit(
                cursor,
                (
                    12,
                    pokemon_y
                )
            )

        app.font0.draw_text(
            app.screen,
            pokemon.nickname,
            25,
            pokemon_y
        )

        if (
            pokemon_index
            == app.player_lead
        ):

            status_text = "ACTIVE"

        elif pokemon.is_fainted():

            status_text = "FAINTED"

        else:

            status_text = ""

        if status_text:

            app.font0.draw_text(
                app.screen,
                status_text,
                100,
                pokemon_y
            )

    selected_pokemon = (
        player_team[
            app.BATTLE_POKEMON_SELECT_index
        ]
    )

    selected_sprite = (
        selected_pokemon.front_sprite_anim
        if app.option_pkmn_animation
        else selected_pokemon.front_sprite
    )

    app.screen.blit(
        selected_sprite,
        (
            164,
            24
        )
    )

    app.font0.draw_text(
        app.screen,
        (
            f"HP "
            f"{selected_pokemon.hp_current}"
            f"/{selected_pokemon.hp_max}"
        ),
        147,
        96
    )

    if (
        app.BATTLE_POKEMON_SELECT_error
        is not None
    ):

        error_text = (
            app.BATTLE_POKEMON_SELECT_error
        )

        error_width = (
            len(
                error_text
            )
            * app.font0.spacing
            + 6
        )

        error_x = max(
            9,
            popup_x
            + popup_width
            - error_width
            - 3
        )

        pygame.draw.rect(
            app.screen,
            COLOR_WHITE,
            (
                error_x,
                95,
                error_width,
                15
            )
        )

        app.font0.draw_text(
            app.screen,
            error_text,
            error_x + 3,
            97
        )

def draw_BATTLE_INFO_SELECT():

    app.screen.fill(
        COLOR_WHITE
    )

    details_selected = (
        app.BATTLE_INFO_SELECT_section
        == "DETAILS"
    )

    team_selected = (
        app.BATTLE_INFO_SELECT_section
        == "TEAM"
    )

    #
    # BATTLE DETAILS is a separate default option above the team
    # grid. Confirming it opens the temporary-condition list.
    #

    if details_selected:

        pygame.draw.rect(
            app.screen,
            COLOR_BLACK,
            (
                70,
                1,
                100,
                14
            ),
            1
        )

    app.font0.draw_text(
        app.screen,
        "BATTLE DETAILS",
        74,
        3
    )

    app.font0.draw_text(
        app.screen,
        "YOUR TEAM",
        8,
        17
    )

    app.font0.draw_text(
        app.screen,
        "OPPONENT",
        145,
        17
    )

    player_team = (
        app.player_team
        or []
    )

    opponent_team = (
        app.opponent_team
        or []
    )

    player_x_positions = (
        2,
        34,
        66
    )

    opponent_x_positions = (
        112,
        144,
        176
    )

    y_positions = (
        29,
        79
    )

    selected_column = (
        app.BATTLE_INFO_SELECT_column
    )

    selected_row = (
        app.BATTLE_INFO_SELECT_row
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

    slots_to_draw = []

    for team_index in range(
        6
    ):

        row = (
            team_index
            // 3
        )

        column = (
            team_index
            % 3
        )

        player_pokemon = None

        if (
            team_index
            < len(
                player_team
            )
        ):

            player_pokemon = (
                player_team[
                    team_index
                ]
            )

        player_selected = (
            team_selected
            and
            selected_column
            == column
            and
            selected_row
            == row
        )

        slots_to_draw.append(
            {
                "pokemon": player_pokemon,
                "x": (
                    player_x_positions[
                        column
                    ]
                ),
                "y": (
                    y_positions[
                        row
                    ]
                ),
                "selected": player_selected,
                "active": (
                    team_index
                    == player_lead
                ),
                "concealed": False,
                "known": (
                    player_pokemon
                    is not None
                )
            }
        )

        opponent_pokemon = None
        opponent_concealed = False

        if (
            team_index
            < len(
                opponent_team
            )
        ):

            opponent_is_visible = (
                is_battle_opponent_pokemon_revealed(
                    team_index
                )
            )

            if opponent_is_visible:

                opponent_pokemon = (
                    opponent_team[
                        team_index
                    ]
                )

            else:

                opponent_concealed = True

        opponent_selected = (
            team_selected
            and
            selected_column
            == column + 3
            and
            selected_row
            == row
        )

        slots_to_draw.append(
            {
                "pokemon": opponent_pokemon,
                "x": (
                    opponent_x_positions[
                        column
                    ]
                ),
                "y": (
                    y_positions[
                        row
                    ]
                ),
                "selected": opponent_selected,
                "active": (
                    team_index
                    == opponent_lead
                    and
                    opponent_pokemon
                    is not None
                ),
                "concealed": opponent_concealed,
                "known": (
                    opponent_pokemon
                    is not None
                )
            }
        )

    #
    # Unknown and empty slots are drawn first.
    #

    for slot in slots_to_draw:

        if slot[
            "selected"
        ]:

            continue

        if slot[
            "known"
        ]:

            continue

        draw_BATTLE_INFO_pokemon_slot(
            pokemon=slot[
                "pokemon"
            ],
            x=slot[
                "x"
            ],
            y=slot[
                "y"
            ],
            selected=False,
            active=slot[
                "active"
            ],
            concealed=slot[
                "concealed"
            ]
        )

    #
    # Known Pokemon are drawn above empty backgrounds.
    #

    for slot in slots_to_draw:

        if slot[
            "selected"
        ]:

            continue

        if not slot[
            "known"
        ]:

            continue

        draw_BATTLE_INFO_pokemon_slot(
            pokemon=slot[
                "pokemon"
            ],
            x=slot[
                "x"
            ],
            y=slot[
                "y"
            ],
            selected=False,
            active=slot[
                "active"
            ],
            concealed=False
        )

    #
    # The selected team slot is drawn last.
    #

    for slot in slots_to_draw:

        if not slot[
            "selected"
        ]:

            continue

        draw_BATTLE_INFO_pokemon_slot(
            pokemon=slot[
                "pokemon"
            ],
            x=slot[
                "x"
            ],
            y=slot[
                "y"
            ],
            selected=True,
            active=slot[
                "active"
            ],
            concealed=slot[
                "concealed"
            ]
        )

    pygame.draw.rect(
        app.screen,
        COLOR_WHITE,
        (
            0,
            129,
            W_SCREEN_LOGICAL,
            31
        )
    )

    pygame.draw.line(
        app.screen,
        COLOR_BLACK,
        (
            0,
            128
        ),
        (
            W_SCREEN_LOGICAL,
            128
        )
    )

    if details_selected:

        player_pokemon = (
            get_battle_side_active_pokemon(
                TEXT_BATTLE_SIDE_0
            )
        )

        if player_pokemon is None:

            app.font0.draw_text(
                app.screen,
                "NO ACTIVE POKEMON",
                8,
                135
            )

        else:

            app.font0.draw_text(
                app.screen,
                player_pokemon.nickname,
                8,
                135
            )

            app.font0.draw_text(
                app.screen,
                "TEMPORARY CONDITIONS",
                112,
                135
            )

        return

    selected_team_index = (
        selected_row
        * 3
    )

    selected_pokemon = None
    selected_is_known = False
    selected_is_empty = False

    if selected_column < 3:

        selected_team_index += (
            selected_column
        )

        if (
            selected_team_index
            < len(
                player_team
            )
        ):

            selected_pokemon = (
                player_team[
                    selected_team_index
                ]
            )

            selected_is_known = True

        else:

            selected_is_empty = True

    else:

        selected_team_index += (
            selected_column
            - 3
        )

        if (
            selected_team_index
            < len(
                opponent_team
            )
        ):

            if (
                is_battle_opponent_pokemon_revealed(
                    selected_team_index
                )
            ):

                selected_pokemon = (
                    opponent_team[
                        selected_team_index
                    ]
                )

                selected_is_known = True

        else:

            selected_is_empty = True

    if (
        selected_pokemon
        is not None
        and
        selected_is_known
    ):

        app.font0.draw_text(
            app.screen,
            selected_pokemon.nickname,
            8,
            135
        )

        app.font0.draw_text(
            app.screen,
            (
                f"HP "
                f"{selected_pokemon.hp_current}"
                f"/{selected_pokemon.hp_max}"
            ),
            112,
            135
        )

    elif selected_is_empty:

        app.font0.draw_text(
            app.screen,
            "EMPTY SLOT",
            8,
            135
        )

    else:

        app.font0.draw_text(
            app.screen,
            "UNKNOWN POKEMON",
            8,
            135
        )

def draw_BATTLE_INTRO_POKEMON_APPEAR():

    draw_battle_background()

    player_pokemon = (
        get_active_player_pokemon()
    )

    if player_pokemon is not None:

        app.screen.blit(
            player_pokemon.back_sprite,
            (
                X_BATTLE_INTRO_PLAYER_POKEMON,
                int(
                    app.BATTLE_INTRO_player_pokemon_y
                )
            )
        )

    opponent_pokemon = (
        get_active_opponent_pokemon()
    )

    if (
        app.BATTLE_INTRO_opponent_ball_visible
    ):

        opponent_pokeball = (
            get_pokeball_sprite(
                app.BATTLE_INTRO_opponent_ball_row
            )
        )

        if opponent_pokeball is not None:

            app.screen.blit(
                opponent_pokeball,
                (
                    X_BATTLE_INTRO_OPPONENT_BALL,
                    Y_BATTLE_INTRO_OPPONENT_BALL
                )
            )

    if (
        opponent_pokemon is not None
        and
        app.BATTLE_INTRO_opponent_pokemon_alpha
        > 0
    ):

        if app.option_pkmn_animation:

            opponent_sprite = (
                opponent_pokemon.front_sprite_anim
            )

        else:

            opponent_sprite = (
                opponent_pokemon.front_sprite
            )

        opponent_sprite_with_alpha = (
            opponent_sprite.copy()
        )

        opponent_sprite_with_alpha.set_alpha(
            app.BATTLE_INTRO_opponent_pokemon_alpha
        )

        app.screen.blit(
            opponent_sprite_with_alpha,
            (
                X_BATTLE_INTRO_OPPONENT_POKEMON,
                Y_BATTLE_INTRO_OPPONENT_POKEMON
            )
        )

    if (
        app.state
        != BATTLE_INTRO_POKEMON_APPEAR
    ):

        draw_battle_hud()

    if battle_frame is not None:

        app.screen.blit(
            battle_frame,
            (
                0,
                H_SCREEN_LOGICAL
                - H_BATTLE_FRAME
            )
        )

    #
    # The send-out text belongs only to the actual intro state.
    # Other battle states reuse this function solely to draw the
    # completed battlefield.
    #

    if (
        app.state
        != BATTLE_INTRO_POKEMON_APPEAR
    ):

        return

    draw_battle_text()

    animation_complete = (
        app.BATTLE_INTRO_player_pokemon_y
        == Y_BATTLE_INTRO_PLAYER_POKEMON_END
        and
        app.BATTLE_INTRO_opponent_pokemon_alpha
        >= 255
        and
        not app.BATTLE_INTRO_opponent_ball_visible
    )

    if (
        animation_complete
        and
        app.BATTLE_text_complete
        and
        should_draw_flashing_cursor()
    ):

        app.screen.blit(
            cursor,
            (
                227,
                143
            )
        )

def draw_BATTLE_RESOLVE_TURN():

    draw_BATTLE_INTRO_POKEMON_APPEAR()

def draw_BATTLE_PRE_TURN():

    draw_BATTLE_INTRO_POKEMON_APPEAR()


def draw_BATTLE_COMMAND():

    draw_BATTLE_INTRO_POKEMON_APPEAR()

    player_pokemon = None

    if (
        app.player_team is not None
        and
        app.player_lead is not None
        and
        0
        <= app.player_lead
        < len(
            app.player_team
        )
    ):

        player_pokemon = (
            app.player_team[
                app.player_lead
            ]
        )

    if player_pokemon is None:

        pokemon_name = (
            "POKEMON"
        )

    else:

        pokemon_name = (
            player_pokemon.nickname
        )

    app.font0.draw_text(
        app.screen,
        "WHAT WILL",
        8,
        119
    )

    app.font0.draw_text(
        app.screen,
        (
            f"{pokemon_name} DO?"
        ),
        8,
        133
    )

    command_positions = (
        (
            (
                "FIGHT",
                142,
                119
            ),
            (
                "PKMN",
                196,
                119
            )
        ),
        (
            (
                "INFO",
                142,
                139
            ),
            (
                "CALC",
                196,
                139
            )
        )
    )

    selected_command = (
        command_positions[
            app.BATTLE_COMMAND_row
        ][
            app.BATTLE_COMMAND_column
        ]
    )

    selected_x = (
        selected_command[1]
    )

    selected_y = (
        selected_command[2]
    )

    app.screen.blit(
        cursor,
        (
            selected_x - 11,
            selected_y
        )
    )

    for command_row in (
        command_positions
    ):

        for (
            command_text,
            command_x,
            command_y
        ) in command_row:

            app.font0.draw_text(
                app.screen,
                command_text,
                command_x,
                command_y
            )

def draw_BATTLE_INTRO_POKEBALL_THROW():

    draw_battle_background()

    player_pokeball = (
        get_pokeball_sprite(
            NUM_POKEBALL_CLOSED_ROW
        )
    )

    if player_pokeball is not None:

        rotated_pokeball = (
            pygame.transform.rotate(
                player_pokeball,
                -app.BATTLE_INTRO_player_ball_rotation
            )
        )

        rotated_rect = (
            rotated_pokeball.get_rect(
                center=(
                    int(
                        app.BATTLE_INTRO_player_ball_x
                        + player_pokeball.get_width()
                        / 2
                    ),
                    int(
                        app.BATTLE_INTRO_player_ball_y
                        + player_pokeball.get_height()
                        / 2
                    )
                )
            )
        )

        app.screen.blit(
            rotated_pokeball,
            rotated_rect
        )

    opponent_pokeball = (
        get_pokeball_sprite(
            NUM_POKEBALL_CLOSED_ROW
        )
    )

    if opponent_pokeball is not None:

        app.screen.blit(
            opponent_pokeball,
            (
                X_BATTLE_INTRO_OPPONENT_BALL,
                Y_BATTLE_INTRO_OPPONENT_BALL
            )
        )

    if battle_frame is not None:

        app.screen.blit(
            battle_frame,
            (
                0,
                H_SCREEN_LOGICAL
                - H_BATTLE_FRAME
            )
        )

def draw_ONLINE_MENU():

    app.screen.fill(
        COLOR_WHITE
    )

    app.font0.draw_text(
        app.screen,
        "ONLINE MULTIPLAYER",
        40,
        35
    )

    options = (
        "Create Room",
        "Join Room"
    )

    for index, option in enumerate(
        options
    ):

        y = (
            75
            + index * 22
        )

        if (
            index
            == app.ONLINE_MENU_index
        ):

            app.screen.blit(
                cursor,
                (
                    30,
                    y
                )
            )

        app.font0.draw_text(
            app.screen,
            option,
            45,
            y
        )


def draw_ONLINE_HOST():

    app.screen.fill(
        COLOR_WHITE
    )

    app.font0.draw_text(
        app.screen,
        "CREATE ONLINE ROOM",
        38,
        25
    )

    status = (
        app.ONLINE_status
        or
        "CONNECTING"
    )

    app.font0.draw_text(
        app.screen,
        status,
        55,
        55
    )

    if (
        app.ONLINE_room_code
    ):

        app.font0.draw_text(
            app.screen,
            "ROOM CODE",
            75,
            82
        )

        app.font0.draw_text(
            app.screen,
            app.ONLINE_room_code,
            94,
            101
        )

        app.font0.draw_text(
            app.screen,
            "SEND THIS CODE",
            63,
            122
        )

    if (
        app.ONLINE_error
        is not None
    ):

        app.font0.draw_text(
            app.screen,
            app.ONLINE_error,
            35,
            142
        )


def draw_ONLINE_JOIN():

    app.screen.fill(
        COLOR_WHITE
    )

    app.font0.draw_text(
        app.screen,
        "JOIN ONLINE ROOM",
        45,
        25
    )

    status = (
        app.ONLINE_status
        or
        "ENTER ROOM CODE"
    )

    app.font0.draw_text(
        app.screen,
        status,
        55,
        55
    )

    if (
        app.ONLINE_join_code
    ):

        app.font0.draw_text(
            app.screen,
            app.ONLINE_join_code,
            94,
            82
        )

    if not app.ONLINE_connected:

        confirm_hint = (
            get_input_hint(
                INPUT_CONFIRM,
                "ENTER CODE"
            )
        )

        app.font0.draw_text(
            app.screen,
            confirm_hint,
            63,
            108
        )

    if (
        app.ONLINE_error
        is not None
    ):

        app.font0.draw_text(
            app.screen,
            app.ONLINE_error,
            35,
            142
        )

def draw_SPECIES_EDIT_controls():

    button_x_label = (
        get_input_label(
            INPUT_BUTTON_X
        )
    )

    button_y_label = (
        get_input_label(
            INPUT_BUTTON_Y
        )
    )

    dex_hint = (
        f"{button_x_label}/"
        f"{button_y_label}:DEX"
    )

    app.font0.draw_text(
        app.screen,
        dex_hint,
        57,
        147
    )


def draw_SPECIES_EDIT():

    app.screen.fill(
        COLOR_WHITE
    )

    #
    # Determine the active ordering.
    #
    # DEXNO and NAME do not remove species.
    # Stat ordering also retains every species in the current
    # type-filtered list.
    #

    if (
        app.SPECIES_EDIT_stat_sort
        is None
    ):

        if (
            app.SPECIES_EDIT_sort_mode
            == "NAME"
        ):

            ordering_text = "NAME"

        else:

            ordering_text = "DEXNO"

    else:

        ordering_text = (
            app.SPECIES_EDIT_stat_sort
        )

    #
    # Determine the active type filter.
    #

    if (
        app.SPECIES_EDIT_type_filter
        is None
    ):

        filter_text = "ALL"

    else:

        filter_text = (
            app.SPECIES_EDIT_type_filter
        )

    #
    # Input-aware ordering labels.
    #
    # Keyboard:
    # A/S
    #
    # Controller:
    # L/R
    #

    previous_order_label = (
        get_input_label(
            INPUT_LEFT_SHOULDER_FRONT
        )
    )

    next_order_label = (
        get_input_label(
            INPUT_RIGHT_SHOULDER_FRONT
        )
    )

    order_hint = (
        f"{previous_order_label}/"
        f"{next_order_label}:"
        f"{ordering_text}"
    )

    #
    # Input-aware filtering labels.
    #
    # Keyboard:
    # D/F
    #
    # Controller:
    # ZL/ZR
    #

    previous_filter_label = (
        get_input_label(
            INPUT_LEFT_SHOULDER_BACK
        )
    )

    next_filter_label = (
        get_input_label(
            INPUT_RIGHT_SHOULDER_BACK
        )
    )

    filter_hint = (
        f"{previous_filter_label}/"
        f"{next_filter_label}:"
        f"{filter_text}"
    )

    #
    # Draw the ordering text on the left.
    #

    app.font0.draw_text(
        app.screen,
        order_hint,
        5,
        2
    )

    #
    # Right-align the filter text.
    #

    filter_hint_width = (
        len(
            filter_hint
        )
        * app.font0.spacing
    )

    filter_hint_x = (
        235
        - filter_hint_width
    )

    filter_hint_x = max(
        125,
        filter_hint_x
    )

    app.font0.draw_text(
        app.screen,
        filter_hint,
        filter_hint_x,
        2
    )

    species_list = (
        app.SPECIES_EDIT_species_list
    )

    preview_pokemon = (
        app.SPECIES_EDIT_preview_pokemon
    )

    #
    # Keep both active controls visible even if the current type
    # filter produces an empty list.
    #

    if len(
        species_list
    ) == 0:

        app.font0.draw_text(
            app.screen,
            "NO SPECIES",
            10,
            40
        )

        draw_SPECIES_EDIT_controls()

        return

    #
    # Keep the selection valid before using it.
    #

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

    start_index = (
        app.SPECIES_EDIT_scroll_row
        * columns
    )

    for visible_index, pokemon in enumerate(
        preview_pokemon
    ):

        species_index = (
            start_index
            + visible_index
        )

        if (
            species_index
            >= len(
                species_list
            )
        ):

            break

        column = (
            visible_index
            % columns
        )

        row = (
            visible_index
            // columns
        )

        x = (
            5
            + column
            * 79
        )

        y = (
            14
            + row
            * 66
        )

        species = (
            species_list[
                species_index
            ]
        )

        draw_SPECIES_EDIT_preview(
            pokemon=pokemon,
            species=species,
            x=x,
            y=y,
            selected=(
                species_index
                == app.SPECIES_EDIT_index
            )
        )

    selected_species = (
        species_list[
            app.SPECIES_EDIT_index
        ]
    )

    app.font0.draw_text(
        app.screen,
        (
            f"NO."
            f"{selected_species.no:03d}"
        ),
        5,
        147
    )

    draw_SPECIES_EDIT_controls()

    if (
        app.SPECIES_EDIT_error
        is not None
    ):

        pygame.draw.rect(
            app.screen,
            COLOR_WHITE,
            (
                55,
                142,
                181,
                18
            )
        )

        app.font0.draw_text(
            app.screen,
            app.SPECIES_EDIT_error,
            58,
            147
        )

    if not app.SPECIES_EDIT_dex_mode:

        return

    #
    # DEX-number entry popup.
    #

    pygame.draw.rect(
        app.screen,
        COLOR_WHITE,
        (
            51,
            43,
            138,
            76
        )
    )

    pygame.draw.rect(
        app.screen,
        COLOR_BLACK,
        (
            51,
            43,
            138,
            76
        ),
        1
    )

    app.font0.draw_text(
        app.screen,
        "GO TO DEX NO.",
        67,
        51
    )

    digit_x_positions = [
        91,
        111,
        131
    ]

    for digit_index, digit in enumerate(
        app.SPECIES_EDIT_dex_digits
    ):

        digit_x = (
            digit_x_positions[
                digit_index
            ]
        )

        if (
            digit_index
            == app.SPECIES_EDIT_dex_digit_index
        ):

            pygame.draw.rect(
                app.screen,
                COLOR_BLACK,
                (
                    digit_x - 4,
                    68,
                    17,
                    19
                ),
                1
            )

        app.font0.draw_text(
            app.screen,
            str(
                digit
            ),
            digit_x,
            72
        )

    confirm_hint = (
        get_input_hint(
            INPUT_CONFIRM,
            "GO"
        )
    )

    cancel_hint = (
        get_input_hint(
            INPUT_CANCEL,
            "BACK"
        )
    )

    app.font0.draw_text(
        app.screen,
        confirm_hint,
        68,
        92
    )

    app.font0.draw_text(
        app.screen,
        cancel_hint,
        68,
        105
    )

def draw_PKMN_INFO_species(
    pokemon
):

    if (
        app.PKMN_INFO_mode
        == "MOVES"
    ):

        learnset_size = len(
            pokemon.learnset
        )

        app.font0.draw_text(
            app.screen,
            "LEARNSET",
            10,
            7
        )

        app.font0.draw_text(
            app.screen,
            pokemon.species_name,
            145,
            7
        )

        cancel_hint = (
            get_input_hint(
                INPUT_CANCEL,
                "BACK"
            )
        )

        if learnset_size == 0:

            app.font0.draw_text(
                app.screen,
                "NO LEARNSET",
                10,
                40
            )

            app.font0.draw_text(
                app.screen,
                cancel_hint,
                145,
                146
            )

            return

        app.PKMN_INFO_learnset_index = max(
            0,
            min(
                app.PKMN_INFO_learnset_index,
                learnset_size - 1
            )
        )

        visible_count = 7

        visible_start = max(
            0,
            min(
                app.PKMN_INFO_learnset_index - 3,
                max(
                    0,
                    learnset_size - visible_count
                )
            )
        )

        visible_end = min(
            learnset_size,
            visible_start + visible_count
        )

        for row, learnset_index in enumerate(
            range(
                visible_start,
                visible_end
            )
        ):

            move = (
                pokemon.learnset[
                    learnset_index
                ]
            )

            y = (
                30
                + row
                * 14
            )

            if (
                app.PKMN_INFO_learnset_index
                == learnset_index
            ):

                pygame.draw.rect(
                    app.screen,
                    COLOR_BLACK,
                    (
                        7,
                        y - 2,
                        132,
                        14
                    ),
                    1
                )

            app.font0.draw_text(
                app.screen,
                move.name,
                10,
                y
            )

        selected_move = (
            pokemon.learnset[
                app.PKMN_INFO_learnset_index
            ]
        )

        if (
            selected_move.type
            in TYPE_POSITIONS
        ):

            app.screen.blit(
                get_type_icon(
                    selected_move.type
                ),
                (
                    160,
                    30
                )
            )

        app.font0.draw_text(
            app.screen,
            selected_move.category,
            150,
            52
        )

        app.font0.draw_text(
            app.screen,
            (
                f"PWR "
                f"{selected_move.power}"
            ),
            150,
            70
        )

        app.font0.draw_text(
            app.screen,
            (
                f"ACC "
                f"{get_move_accuracy_text(selected_move)}"
            ),
            150,
            88
        )

        draw_move_description_line(
            move=selected_move,
            x=8,
            y=129,
            width=224
        )

        app.font0.draw_text(
            app.screen,
            (
                f"{app.PKMN_INFO_learnset_index + 1}"
                f"/{learnset_size}"
            ),
            190,
            112
        )

        app.font0.draw_text(
            app.screen,
            cancel_hint,
            145,
            146
        )

        return

    stat_labels = [
        "HP",
        "ATK",
        "DEF",
        "SPA",
        "SPD",
        "SPE"
    ]

    stat_values = [
        pokemon.hp_base,
        pokemon.attack_base,
        pokemon.defense_base,
        pokemon.special_attack_base,
        pokemon.special_defense_base,
        pokemon.speed_base
    ]

    app.font0.draw_text(
        app.screen,
        pokemon.species_name,
        10,
        8
    )

    for type_index, pokemon_type in enumerate(
        pokemon.species.types
    ):

        app.screen.blit(
            get_type_icon(
                pokemon_type
            ),
            (
                10
                + type_index
                * 32,
                26
            )
        )

    app.font0.draw_text(
        app.screen,
        "SPECIES INFO",
        10,
        48
    )

    app.screen.blit(
        get_display_sprite(
            pokemon
        ),
        (
            166,
            0
        )
    )

    moves_x = 7
    moves_y = 82
    moves_width = 98
    moves_height = 76

    stats_x = 109
    stats_y = 72
    stats_width = 128
    stats_height = 86

    if (
        app.PKMN_INFO_index
        == 3
    ):

        pygame.draw.rect(
            app.screen,
            COLOR_BLACK,
            (
                moves_x,
                moves_y,
                moves_width,
                moves_height
            ),
            1
        )

    if (
        app.PKMN_INFO_index
        == 4
    ):

        pygame.draw.rect(
            app.screen,
            COLOR_BLACK,
            (
                stats_x,
                stats_y,
                stats_width,
                stats_height
            ),
            1
        )

    app.font0.draw_text(
        app.screen,
        "MOVES",
        11,
        85
    )

    for move_index in range(
        4
    ):

        app.font0.draw_text(
            app.screen,
            "?",
            11,
            102
            + move_index
            * 13
        )

    app.font0.draw_text(
        app.screen,
        "BASE",
        113,
        75
    )

    stat_y_positions = [
        88,
        99,
        110,
        121,
        132,
        143
    ]

    for stat_index, (
        label,
        value
    ) in enumerate(
        zip(
            stat_labels,
            stat_values
        )
    ):

        y = (
            stat_y_positions[
                stat_index
            ]
        )

        app.font0.draw_text(
            app.screen,
            f"{label} {value}",
            113,
            y
        )

        draw_small_bar(
            174,
            y + 3,
            value,
            255,
            55,
            6
        )

def draw_small_bar(
    x,
    y,
    value,
    max_value,
    width=36,
    height=6
):

    if max_value <= 0:

        fill_width = 0

    else:

        fill_width = int(
            value
            / max_value
            * width
        )

    fill_width = max(
        0,
        min(
            width,
            fill_width
        )
    )

    pygame.draw.rect(
        app.screen,
        COLOR_BLACK,
        (
            x,
            y,
            width,
            height
        ),
        1
    )

    if fill_width > 0:

        pygame.draw.rect(
            app.screen,
            COLOR_BLACK,
            (
                x,
                y,
                fill_width,
                height
            )
        )

def draw_PKMN_INFO_moves(
    pokemon
):

    if app.PKMN_INFO_editable:

        title = "EDIT MOVES"

    elif app.PKMN_INFO_species:

        title = "LEARNSET"

    else:

        title = "MOVES"

    app.font0.draw_text(
        app.screen,
        title,
        10,
        7
    )

    app.font0.draw_text(
        app.screen,
        pokemon.species_name,
        145,
        7
    )

    if (
        app.PKMN_INFO_selecting_move
    ):

        learnset_size = len(
            pokemon.learnset
        )

        cancel_hint = (
            get_input_hint(
                INPUT_CANCEL,
                "BACK"
            )
        )

        if learnset_size == 0:

            app.font0.draw_text(
                app.screen,
                "NO LEARNSET",
                10,
                40
            )

            app.font0.draw_text(
                app.screen,
                cancel_hint,
                145,
                146
            )

            return

        app.PKMN_INFO_learnset_index = max(
            0,
            min(
                app.PKMN_INFO_learnset_index,
                learnset_size - 1
            )
        )

        selected_move = (
            pokemon.learnset[
                app.PKMN_INFO_learnset_index
            ]
        )

        app.font0.draw_text(
            app.screen,
            (
                "SLOT "
                f"{app.PKMN_INFO_move_index + 1}"
            ),
            10,
            24
        )

        visible_count = 6

        visible_start = max(
            0,
            min(
                app.PKMN_INFO_learnset_index - 2,
                max(
                    0,
                    learnset_size - visible_count
                )
            )
        )

        visible_end = min(
            learnset_size,
            visible_start + visible_count
        )

        for row, learnset_index in enumerate(
            range(
                visible_start,
                visible_end
            )
        ):

            move = (
                pokemon.learnset[
                    learnset_index
                ]
            )

            y = (
                40
                + row
                * 14
            )

            if (
                app.PKMN_INFO_learnset_index
                == learnset_index
            ):

                pygame.draw.rect(
                    app.screen,
                    COLOR_BLACK,
                    (
                        7,
                        y - 2,
                        132,
                        14
                    ),
                    1
                )

            app.font0.draw_text(
                app.screen,
                move.name,
                10,
                y
            )

        if (
            selected_move.type
            in TYPE_POSITIONS
        ):

            app.screen.blit(
                get_type_icon(
                    selected_move.type
                ),
                (
                    160,
                    40
                )
            )

        app.font0.draw_text(
            app.screen,
            selected_move.category,
            150,
            62
        )

        app.font0.draw_text(
            app.screen,
            (
                f"PWR "
                f"{selected_move.power}"
            ),
            150,
            80
        )

        app.font0.draw_text(
            app.screen,
            (
                f"ACC "
                f"{get_move_accuracy_text(selected_move)}"
            ),
            150,
            98
        )

        app.font0.draw_text(
            app.screen,
            (
                f"{app.PKMN_INFO_learnset_index + 1}"
                f"/{learnset_size}"
            ),
            190,
            112
        )

        draw_move_description_line(
            move=selected_move,
            x=8,
            y=129,
            width=224
        )

        if (
            app.PKMN_INFO_error
            is not None
        ):

            pygame.draw.rect(
                app.screen,
                COLOR_WHITE,
                (
                    102,
                    111,
                    135,
                    15
                )
            )

            app.font0.draw_text(
                app.screen,
                app.PKMN_INFO_error,
                105,
                113
            )

        if app.PKMN_INFO_editable:

            confirm_hint = (
                get_input_hint(
                    INPUT_CONFIRM,
                    "SET"
                )
            )

            app.font0.draw_text(
                app.screen,
                confirm_hint,
                85,
                146
            )

        app.font0.draw_text(
            app.screen,
            cancel_hint,
            165,
            146
        )

        return

    move_slots = []

    for move_index in range(
        4
    ):

        if (
            move_index
            < len(
                pokemon.moves
            )
        ):

            move_slots.append(
                pokemon.moves[
                    move_index
                ]
            )

        else:

            move_slots.append(
                None
            )

    app.PKMN_INFO_move_index = max(
        0,
        min(
            app.PKMN_INFO_move_index,
            4
        )
    )

    for index, move in enumerate(
        move_slots
    ):

        y = (
            30
            + index
            * 22
        )

        if (
            app.PKMN_INFO_move_index
            == index
        ):

            pygame.draw.rect(
                app.screen,
                COLOR_BLACK,
                (
                    7,
                    y - 3,
                    138,
                    18
                ),
                1
            )

        if move is None:

            move_name = "EMPTY"

        else:

            move_name = (
                move.name
            )

        app.font0.draw_text(
            app.screen,
            (
                f"{index + 1} "
                f"{move_name}"
            ),
            10,
            y
        )

    selected_move = None

    if (
        0
        <= app.PKMN_INFO_move_index
        < len(
            move_slots
        )
    ):

        selected_move = (
            move_slots[
                app.PKMN_INFO_move_index
            ]
        )

    if selected_move is not None:

        if (
            selected_move.type
            in TYPE_POSITIONS
        ):

            app.screen.blit(
                get_type_icon(
                    selected_move.type
                ),
                (
                    160,
                    30
                )
            )

        app.font0.draw_text(
            app.screen,
            selected_move.category,
            150,
            52
        )

        app.font0.draw_text(
            app.screen,
            (
                f"PWR "
                f"{selected_move.power}"
            ),
            150,
            70
        )

        app.font0.draw_text(
            app.screen,
            (
                f"ACC "
                f"{get_move_accuracy_text(selected_move)}"
            ),
            150,
            88
        )

        if app.PKMN_INFO_editable:

            confirm_hint = (
                get_input_hint(
                    INPUT_CONFIRM,
                    "CHANGE"
                )
            )

            app.font0.draw_text(
                app.screen,
                confirm_hint,
                145,
                108
            )

        else:

            app.font0.draw_text(
                app.screen,
                "READ ONLY",
                165,
                108
            )

        draw_move_description_line(
            move=selected_move,
            x=8,
            y=123,
            width=224
        )

    elif (
        app.PKMN_INFO_move_index
        < 4
    ):

        app.font0.draw_text(
            app.screen,
            "EMPTY SLOT",
            150,
            52
        )

    if (
        app.PKMN_INFO_move_index
        == 4
    ):

        pygame.draw.rect(
            app.screen,
            COLOR_BLACK,
            (
                7,
                141,
                62,
                17
            ),
            1
        )

    app.font0.draw_text(
        app.screen,
        "BACK",
        10,
        144
    )

def draw_PKMN_INFO():

    app.screen.fill(
        COLOR_WHITE
    )

    pokemon = (
        app.PKMN_INFO_pokemon
    )

    if pokemon is None:

        app.font0.draw_text(
            app.screen,
            "NO POKEMON",
            10,
            10
        )

        return

    if app.PKMN_INFO_species:

        draw_PKMN_INFO_species(
            pokemon
        )

        return

    if (
        app.PKMN_INFO_mode
        == "MOVES"
    ):

        draw_PKMN_INFO_moves(
            pokemon
        )

        return

    stat_labels = [
        "HP",
        "ATK",
        "DEF",
        "SPA",
        "SPD",
        "SPE"
    ]

    nature_stat_names = [
        None,
        "atk",
        "def",
        "spatk",
        "spdef",
        "spe"
    ]

    if (
        app.PKMN_INFO_info_mode
        == "ACTUAL"
    ):

        panel_title = "ACTUAL"

        stat_values = [
            pokemon.hp_max,
            pokemon.attack,
            pokemon.defense,
            pokemon.special_attack,
            pokemon.special_defense,
            pokemon.speed
        ]

        stat_bar_max = 714

    elif (
        app.PKMN_INFO_info_mode
        == "BASE"
    ):

        panel_title = "BASE"

        stat_values = [
            pokemon.hp_base,
            pokemon.attack_base,
            pokemon.defense_base,
            pokemon.special_attack_base,
            pokemon.special_defense_base,
            pokemon.speed_base
        ]

        stat_bar_max = 255

    else:

        panel_title = "EVS"

        stat_values = [
            pokemon.hp_ev,
            pokemon.attack_ev,
            pokemon.defense_ev,
            pokemon.special_attack_ev,
            pokemon.special_defense_ev,
            pokemon.speed_ev
        ]

        stat_bar_max = 252

    if (
        app.PKMN_INFO_mode
        == "STATS"
    ):

        if (
            app.PKMN_INFO_stats_index
            == 0
        ):

            pygame.draw.rect(
                app.screen,
                COLOR_BLACK,
                (
                    7,
                    5,
                    75,
                    17
                ),
                1
            )

        app.font0.draw_text(
            app.screen,
            panel_title,
            10,
            8
        )

        if (
            app.PKMN_INFO_stats_index
            == 1
        ):

            pygame.draw.rect(
                app.screen,
                COLOR_BLACK,
                (
                    7,
                    23,
                    140,
                    17
                ),
                1
            )

        app.font0.draw_text(
            app.screen,
            f"NATURE {pokemon.nature.name}",
            10,
            26
        )

        if (
            app.PKMN_INFO_stats_index
            == 2
        ):

            pygame.draw.rect(
                app.screen,
                COLOR_BLACK,
                (
                    7,
                    41,
                    85,
                    17
                ),
                1
            )

        app.font0.draw_text(
            app.screen,
            f"LEVEL {pokemon.level}",
            10,
            44
        )

        for index, (
            label,
            value
        ) in enumerate(
            zip(
                stat_labels,
                stat_values
            )
        ):

            y = (
                63 + index * 13
            )

            nature_stat_name = (
                nature_stat_names[
                    index
                ]
            )

            nature_symbol = ""

            if (
                nature_stat_name
                is not None
            ):

                nature_symbol = (
                    pokemon.nature_symbol(
                        nature_stat_name
                    )
                )

            if (
                app.PKMN_INFO_stats_index
                == index + 3
            ):

                pygame.draw.rect(
                    app.screen,
                    COLOR_BLACK,
                    (
                        7,
                        y - 2,
                        145,
                        14
                    ),
                    1
                )

            app.font0.draw_text(
                app.screen,
                (
                    f"{label} "
                    f"{value}"
                    f"{nature_symbol}"
                ),
                10,
                y
            )

            draw_small_bar(
                72,
                y + 4,
                value,
                stat_bar_max,
                70
            )

        ev_total = (
            pokemon.hp_ev
            + pokemon.attack_ev
            + pokemon.defense_ev
            + pokemon.special_attack_ev
            + pokemon.special_defense_ev
            + pokemon.speed_ev
        )

        app.font0.draw_text(
            app.screen,
            f"EV {ev_total}/508",
            166,
            112
        )

        if (
            app.PKMN_INFO_error
            is not None
        ):

            pygame.draw.rect(
                app.screen,
                COLOR_WHITE,
                (
                    118,
                    139,
                    130,
                    18
                )
            )

            app.font0.draw_text(
                app.screen,
                app.PKMN_INFO_error,
                121,
                142
            )

        if (
            app.PKMN_INFO_stats_index
            == 9
        ):

            pygame.draw.rect(
                app.screen,
                COLOR_BLACK,
                (
                    7,
                    141,
                    62,
                    17
                ),
                1
            )

        app.font0.draw_text(
            app.screen,
            "BACK",
            10,
            144
        )

        app.screen.blit(
            get_display_sprite(
                pokemon
            ),
            (
                166,
                0
            )
        )

        return

    if (
        app.PKMN_INFO_index
        == 0
    ):

        pygame.draw.rect(
            app.screen,
            COLOR_BLACK,
            (
                7,
                5,
                115,
                17
            ),
            1
        )

    app.font0.draw_text(
        app.screen,
        pokemon.species_name,
        10,
        8
    )

    for type_index, pokemon_type in enumerate(
        pokemon.species.types
    ):

        app.screen.blit(
            get_type_icon(
                pokemon_type
            ),
            (
                10 + type_index * 32,
                26
            )
        )

    if (
        app.PKMN_INFO_index
        == 1
    ):

        pygame.draw.rect(
            app.screen,
            COLOR_BLACK,
            (
                7,
                45,
                145,
                17
            ),
            1
        )

    app.font0.draw_text(
        app.screen,
        f"NAME {pokemon.nickname}",
        10,
        48
    )

    if (
        app.PKMN_INFO_index
        == 2
    ):

        pygame.draw.rect(
            app.screen,
            COLOR_BLACK,
            (
                7,
                63,
                90,
                17
            ),
            1
        )

    app.font0.draw_text(
        app.screen,
        (
            "SHINY? YES"
            if pokemon.is_shiny
            else "SHINY? NO"
        ),
        10,
        66
    )

    app.screen.blit(
        get_display_sprite(
            pokemon
        ),
        (
            166,
            0
        )
    )

    moves_x = 7
    moves_y = 82
    moves_width = 98
    moves_height = 76

    stats_x = 109
    stats_y = 72
    stats_width = 128
    stats_height = 86

    if (
        app.PKMN_INFO_index
        == 3
    ):

        pygame.draw.rect(
            app.screen,
            COLOR_BLACK,
            (
                moves_x,
                moves_y,
                moves_width,
                moves_height
            ),
            1
        )

    if (
        app.PKMN_INFO_index
        == 4
    ):

        pygame.draw.rect(
            app.screen,
            COLOR_BLACK,
            (
                stats_x,
                stats_y,
                stats_width,
                stats_height
            ),
            1
        )

    app.font0.draw_text(
        app.screen,
        "MOVES",
        11,
        85
    )

    for index, move in enumerate(
        pokemon.moves
    ):

        app.font0.draw_text(
            app.screen,
            move.name,
            11,
            102 + index * 13
        )

    app.font0.draw_text(
        app.screen,
        panel_title,
        113,
        75
    )

    main_stat_y_positions = [
        88,
        99,
        110,
        121,
        132,
        143
    ]

    for index, (
        label,
        value
    ) in enumerate(
        zip(
            stat_labels,
            stat_values
        )
    ):

        y = (
            main_stat_y_positions[
                index
            ]
        )

        nature_stat_name = (
            nature_stat_names[
                index
            ]
        )

        nature_symbol = ""

        if (
            nature_stat_name
            is not None
        ):

            nature_symbol = (
                pokemon.nature_symbol(
                    nature_stat_name
                )
            )

        app.font0.draw_text(
            app.screen,
            (
                f"{label} "
                f"{value}"
                f"{nature_symbol}"
            ),
            113,
            y
        )

        draw_small_bar(
            174,
            y + 3,
            value,
            stat_bar_max,
            55,
            6
        )


def draw_DAMAGE_CALCULATOR():

    app.screen.fill(
        COLOR_WHITE
    )

    if (
        app.DAMAGE_CALCULATOR_battle_mode
    ):

        title = (
            "BATTLE CALCULATOR"
        )

        calculator_options = [
            "PKMN",
            "EDIT"
        ]

    else:

        title = (
            "DAMAGE CALCULATOR"
        )

        calculator_options = [
            "IMPORT",
            "EDIT",
            "SAVE"
        ]

    app.font0.draw_text(
        app.screen,
        title,
        10,
        5
    )

    attacker = (
        app.DAMAGE_CALCULATOR_attacker
    )

    defender = (
        app.DAMAGE_CALCULATOR_defender
    )

    if attacker is not None:

        app.font0.draw_text(
            app.screen,
            attacker.nickname,
            10,
            20
        )

        attacker_sprite = (
            attacker.front_sprite_anim
            if app.option_pkmn_animation
            else attacker.front_sprite
        )

        app.screen.blit(
            attacker_sprite,
            (
                10,
                35
            )
        )

    if defender is not None:

        app.font0.draw_text(
            app.screen,
            defender.nickname,
            170,
            20
        )

        defender_sprite = (
            defender.front_sprite_anim
            if app.option_pkmn_animation
            else defender.front_sprite
        )

        app.screen.blit(
            defender_sprite,
            (
                170,
                35
            )
        )

    for index, text in enumerate(
        calculator_options
    ):

        y = (
            108
            + index
            * 15
        )

        if (
            app.DAMAGE_CALCULATOR_column
            == 0
            and
            app.DAMAGE_CALCULATOR_index
            == index
        ):

            pygame.draw.rect(
                app.screen,
                COLOR_BLACK,
                (
                    5,
                    y - 1,
                    55,
                    15
                ),
                1
            )

        app.font0.draw_text(
            app.screen,
            text,
            10,
            y
        )

    if attacker is not None:

        for index, move in enumerate(
            attacker.moves
        ):

            y = (
                30
                + index
                * 15
            )

            if (
                app.DAMAGE_CALCULATOR_column
                == 1
                and
                app.DAMAGE_CALCULATOR_index
                == index
            ):

                pygame.draw.rect(
                    app.screen,
                    COLOR_BLACK,
                    (
                        80,
                        y - 1,
                        80,
                        15
                    ),
                    1
                )

            app.font0.draw_text(
                app.screen,
                move.name,
                85,
                y
            )

    for index, text in enumerate(
        calculator_options
    ):

        y = (
            108
            + index
            * 15
        )

        if (
            app.DAMAGE_CALCULATOR_column
            == 2
            and
            app.DAMAGE_CALCULATOR_index
            == index
        ):

            pygame.draw.rect(
                app.screen,
                COLOR_BLACK,
                (
                    175,
                    y - 1,
                    60,
                    15
                ),
                1
            )

        app.font0.draw_text(
            app.screen,
            text,
            180,
            y
        )

    selected_move = None

    if (
        attacker is not None
        and
        app.DAMAGE_CALCULATOR_column
        == 1
        and
        0
        <= app.DAMAGE_CALCULATOR_index
        < len(
            attacker.moves
        )
    ):

        selected_move = (
            attacker.moves[
                app.DAMAGE_CALCULATOR_index
            ]
        )

    if selected_move is not None:

        draw_move_description_line(
            move=selected_move,
            x=8,
            y=96,
            width=224
        )

        if (
            selected_move.type
            in TYPE_POSITIONS
        ):

            app.screen.blit(
                get_type_icon(
                    selected_move.type
                ),
                (
                    60,
                    112
                )
            )

        app.font0.draw_text(
            app.screen,
            selected_move.category.upper(),
            95,
            115
        )

        app.font0.draw_text(
            app.screen,
            (
                f"PWR "
                f"{selected_move.power}"
            ),
            60,
            132
        )

        app.font0.draw_text(
            app.screen,
            (
                f"ACC "
                f"{get_move_accuracy_text(selected_move)}"
            ),
            120,
            132
        )

    if (
        selected_move is not None
        and
        defender is not None
    ):

        (
            min_percent,
            max_percent
        ) = (
            calculate_damage_percent_range(
                attacker,
                defender,
                selected_move
            )
        )

        app.font0.draw_text(
            app.screen,
            (
                f"MIN "
                f"{min_percent:.1f}%"
            ),
            60,
            144
        )

        app.font0.draw_text(
            app.screen,
            (
                f"MAX "
                f"{max_percent:.1f}%"
            ),
            120,
            144
        )

def get_recommended_battle_move_index(
    player_pokemon,
    opponent_pokemon
):

    if (
        player_pokemon is None
        or
        opponent_pokemon is None
    ):

        return None

    moves = (
        player_pokemon.moves[
            :4
        ]
    )

    if len(
        moves
    ) == 0:

        return None

    recommended_index = None
    recommended_damage = None

    for move_index, move in enumerate(
        moves
    ):

        (
            min_percent,
            max_percent
        ) = (
            calculate_damage_percent_range(
                player_pokemon,
                opponent_pokemon,
                move
            )
        )

        if (
            recommended_damage is None
            or
            max_percent
            > recommended_damage
        ):

            recommended_index = (
                move_index
            )

            recommended_damage = (
                max_percent
            )

    return recommended_index

def draw_SINGLE_DEFEND_GYM():

    app.screen.fill(
        COLOR_WHITE
    )

    start = (
        app.SINGLE_DEFEND_GYM_scroll
    )

    end = min(
        len(app.gyms_data),
        start + 2
    )

    for screen_row, SINGLE_DEFEND_GYM_index in enumerate(
        range(start, end)
    ):

        gym = (
            app.gyms_data[
                SINGLE_DEFEND_GYM_index
            ]
        )

        row_y = (
            10
            +
            screen_row * 72
        )

        #
        # Cursor
        #

        if SINGLE_DEFEND_GYM_index == app.SINGLE_DEFEND_GYM_index:

            app.screen.blit(
                cursor,
                (2, row_y + 8)
            )

        #
        # Type icon
        #

        app.screen.blit(
            get_type_icon(
                gym["type"]
            ),
            (18, row_y + 5)
        )

        #
        # Selected trainer for THIS gym
        #

        trainer_index = (
            app.SINGLE_DEFEND_GYM_trainer_indices.get(
                gym["type"],
                0
            )
        )

        trainer_x = [
            60,
            105,
            150
        ]

        for i, trainer_name in enumerate(
            gym["challengers"]
        ):

            trainer = next(
                t
                for t
                in app.trainers_data
                if t["name"] == trainer_name
            )

            draw_trainer = True

            gym_progress = (
                ensure_gym_progress()
            )

            progress = (
                gym_progress[
                    gym["type"]
                ]
            )

            if (
                SINGLE_DEFEND_GYM_index
                == app.SINGLE_DEFEND_GYM_index
                and
                i
                == trainer_index
            ):

                draw_trainer = (
                    pygame.time.get_ticks()
                    // 250
                ) % 2 == 0

            if draw_trainer:

                app.screen.blit(
                    get_trainer_sprite(
                        trainer["sprite"]
                    ),
                    (
                        trainer_x[i],
                        row_y
                    )
                )
        selected_trainer = (
            app.SINGLE_DEFEND_GYM_trainer_indices.get(
                gym["type"],
                0
            )
        )

        if (
            progress[
                selected_trainer
            ]
        ):

            app.font0.draw_text(
                app.screen,
                "DEFEATED",
                10,
                row_y + 32
            )

        #
        # Progress placeholder
        #

        gym_progress = (
            ensure_gym_progress()
        )

        progress = (
            gym_progress[
                gym["type"]
            ]
        )

        num_defeated = sum(
            progress
        )

        app.font0.draw_text(
            app.screen,
            f"{num_defeated}/3",
            220,
            row_y + 10
        )

def draw_SINGLE_BRACKET():

    app.screen.fill(
        COLOR_WHITE
    )

    app.screen.blit(
        bracket,
        (0, 0)
    )

    app.font0.draw_text(
        app.screen,
        "TOURNAMENT",
        180,
        5
    )

    quarterfinal_positions = [
        (10, 3),
        (10, 22),
        (10, 41),
        (10, 60),
        (10, 79),
        (10, 97),
        (10, 115),
        (10, 134)
    ]

    semifinal_positions = [
        (77, 14),
        (77, 49),
        (77, 85),
        (77, 121)
    ]

    final_positions = [
        (143, 41),
        (143, 91)
    ]

    #
    # Quarterfinals
    #

    for i, participant in enumerate(
        app.tournament_quarterfinals
    ):

        if participant == "PLAYER":
            text = app.player_name
        else:
            text = participant["name"]

        x, y = (
            quarterfinal_positions[i]
        )

        app.font0.draw_text(
            app.screen,
            text,
            x,
            y
        )

    #
    # Semifinals
    #

    for i, participant in enumerate(
        app.tournament_semifinals
    ):

        if participant == "PLAYER":
            text = app.player_name
        else:
            text = participant["name"]

        x, y = (
            semifinal_positions[i]
        )

        app.font0.draw_text(
            app.screen,
            text,
            x,
            y
        )

    #
    # Finals
    #

    for i, participant in enumerate(
        app.tournament_finals
    ):

        if participant == "PLAYER":
            text = app.player_name
        else:
            text = participant["name"]

        x, y = (
            final_positions[i]
        )

        app.font0.draw_text(
            app.screen,
            text,
            x,
            y
        )

def draw_BATTLE_MOVE_SELECT():

    draw_BATTLE_INTRO_POKEMON_APPEAR()

    player_pokemon = None

    if (
        app.player_team is not None
        and
        app.player_lead is not None
        and
        0
        <= app.player_lead
        < len(
            app.player_team
        )
    ):

        player_pokemon = (
            app.player_team[
                app.player_lead
            ]
        )

    if player_pokemon is None:

        app.font0.draw_text(
            app.screen,
            "NO ACTIVE POKEMON",
            8,
            126
        )

        return

    moves = (
        player_pokemon.moves
    )

    if len(
        moves
    ) == 0:

        app.font0.draw_text(
            app.screen,
            "NO MOVES",
            8,
            126
        )

        return

    app.BATTLE_MOVE_SELECT_index = max(
        0,
        min(
            len(
                moves
            ) - 1,
            app.BATTLE_MOVE_SELECT_index
        )
    )

    selected_move = (
        moves[
            app.BATTLE_MOVE_SELECT_index
        ]
    )

    opponent_pokemon = None

    opponent_team = (
        app.opponent_team
        or []
    )

    if len(
        opponent_team
    ) > 0:

        opponent_lead = (
            app.opponent_lead
        )

        if opponent_lead is None:

            opponent_lead = 0

        opponent_lead = max(
            0,
            min(
                len(
                    opponent_team
                ) - 1,
                opponent_lead
            )
        )

        opponent_pokemon = (
            opponent_team[
                opponent_lead
            ]
        )

    if (
        app.BATTLE_MOVE_SELECT_show_info
    ):

        app.font0.draw_text(
            app.screen,
            selected_move.name.upper(),
            8,
            118
        )

        app.font0.draw_text(
            app.screen,
            selected_move.category.upper(),
            8,
            131
        )

        app.font0.draw_text(
            app.screen,
            (
                f"PWR "
                f"{selected_move.power}"
            ),
            72,
            131
        )

        app.font0.draw_text(
            app.screen,
            (
                f"ACC "
                f"{get_move_accuracy_text(selected_move)}"
            ),
            124,
            131
        )

        if (
            selected_move.type
            in TYPE_POSITIONS
        ):

            app.screen.blit(
                get_type_icon(
                    selected_move.type
                ),
                (
                    198,
                    128
                )
            )

        move_note = str(
            getattr(
                selected_move,
                "note",
                ""
            )
            or
            ""
        ).strip()

        move_description = str(
            getattr(
                selected_move,
                "description",
                ""
            )
            or
            ""
        ).strip()

        #
        # A move's note communicates special battle behavior:
        #
        # - high critical-hit ratio;
        # - guaranteed or chance-based stat effects;
        # - priority;
        # - other supported mechanics.
        #
        # The note takes priority over projected damage because the
        # information panel has only one available bottom line.
        #

        if move_note:

            app.font0.draw_text(
                app.screen,
                move_note.upper(),
                8,
                142
            )

        elif (
            selected_move.category
            == "Status"
            and
            move_description
        ):

            draw_move_description_line(
                move=selected_move,
                x=8,
                y=142,
                width=224
            )

        elif (
            selected_move.category
            != "Status"
            and
            app.option_omniscient
            and
            opponent_pokemon is not None
        ):

            (
                min_percent,
                max_percent
            ) = (
                calculate_damage_percent_range(
                    player_pokemon,
                    opponent_pokemon,
                    selected_move
                )
            )

            app.font0.draw_text(
                app.screen,
                (
                    f"MIN "
                    f"{min_percent:.1f}%"
                ),
                8,
                142
            )

            app.font0.draw_text(
                app.screen,
                (
                    f"MAX "
                    f"{max_percent:.1f}%"
                ),
                102,
                142
            )

        elif (
            selected_move.category
            != "Status"
        ):

            app.font0.draw_text(
                app.screen,
                "MIN ???",
                8,
                142
            )

            app.font0.draw_text(
                app.screen,
                "MAX ???",
                102,
                142
            )

        else:

            app.font0.draw_text(
                app.screen,
                "NO ADDITIONAL EFFECT",
                8,
                142
            )

        return

    recommended_move_index = None

    if app.option_omniscient:

        recommended_move_index = (
            get_recommended_battle_move_index(
                player_pokemon,
                opponent_pokemon
            )
        )

    move_positions = (
        (
            18,
            119
        ),
        (
            138,
            119
        ),
        (
            18,
            139
        ),
        (
            138,
            139
        )
    )

    for move_index, move in enumerate(
        moves[
            :4
        ]
    ):

        move_x, move_y = (
            move_positions[
                move_index
            ]
        )

        move_text = (
            move.name.upper()
        )

        if (
            recommended_move_index
            is not None
            and
            move_index
            == recommended_move_index
        ):

            highlight_width = min(
                96,
                len(
                    move_text
                )
                * app.font0.spacing
                + 4
            )

            pygame.draw.rect(
                app.screen,
                COLOR_YELLOW,
                (
                    move_x - 2,
                    move_y - 1,
                    highlight_width,
                    14
                )
            )

        if (
            move_index
            == app.BATTLE_MOVE_SELECT_index
        ):

            app.screen.blit(
                cursor,
                (
                    move_x - 11,
                    move_y
                )
            )

        app.font0.draw_text(
            app.screen,
            move_text,
            move_x,
            move_y
        )

MOVE_DESCRIPTION_MAX_CHARACTERS = 28


def get_move_description_text(
    move
):

    if move is None:

        return ""

    description = str(
        getattr(
            move,
            "description",
            ""
        )
    ).strip()

    if description == "":

        description = str(
            getattr(
                move,
                "note",
                ""
            )
        ).strip()

    if description == "":

        return "-"

    description = (
        description.upper()
    )

    return (
        description[
            :MOVE_DESCRIPTION_MAX_CHARACTERS
        ]
    )


def draw_move_description_line(
    move,
    x=8,
    y=0,
    width=224
):

    description = (
        get_move_description_text(
            move
        )
    )

    pygame.draw.rect(
        app.screen,
        COLOR_WHITE,
        (
            x - 2,
            y - 2,
            width + 4,
            15
        )
    )

    previous_clip = (
        app.screen.get_clip()
    )

    app.screen.set_clip(
        pygame.Rect(
            x,
            y - 1,
            width,
            14
        )
    )

    app.font0.draw_text(
        app.screen,
        description,
        x,
        y
    )

    app.screen.set_clip(
        previous_clip
    )


def draw_BATTLE_AI_SELECT_ACTION():

    draw_BATTLE_INTRO_POKEMON_APPEAR()

def draw_BATTLE_END():

    app.screen.fill(
        COLOR_WHITE
    )

    if (
        app.connection_socket
        is None
    ):

        app.font0.draw_text(
            app.screen,
            "BATTLE END",
            75,
            75
        )

        return

    app.font0.draw_text(
        app.screen,
        "BATTLE COMPLETE",
        65,
        32
    )

    options = (
        "REMATCH",
        "QUIT"
    )

    for option_index, option_text in enumerate(
        options
    ):

        option_y = (
            66
            + option_index
            * 22
        )

        if (
            app.BATTLE_rematch_local_choice
            is None
            and
            option_index
            == app.BATTLE_END_index
        ):

            app.screen.blit(
                cursor,
                (
                    64,
                    option_y
                )
            )

        app.font0.draw_text(
            app.screen,
            option_text,
            80,
            option_y
        )

    if (
        app.BATTLE_rematch_local_choice
        is not None
    ):

        app.font0.draw_text(
            app.screen,
            "WAITING FOR",
            63,
            122
        )

        app.font0.draw_text(
            app.screen,
            "OPPONENT...",
            69,
            136
        )

def draw_SINGLE_MENU_TRAINER():
    app.screen.fill(COLOR_WHITE)
    app.font0.draw_text(
        app.screen,
        "TRAINER BATTLE",
        10, 5
    )
    options = [
        "Random Team",
        "My Team",
        "Trainer"
    ]
    for i, text in enumerate(options):
        y = 25 + i * 16
        if i == app.SINGLE_MENU_TRAINER_index:
            app.screen.blit(cursor, (10, y))
        app.font0.draw_text(
            app.screen,
            text,
            20, y
        )
    app.screen.blit(
        get_trainer_sprite(app.player_sprite),
        (4,96)
    )
    trainer = (
        app.trainers_data[
            app.SINGLE_MENU_TRAINER_selected_trainer
        ]
    )
    trainer_name = trainer["name"]
    app.font0.draw_text(
        app.screen,
        trainer_name,
        68,
        57
    )
    if (
        trainer_name
        in
        get_trainer_defeats()
    ):
        app.font0.draw_text(
            app.screen,
            "DEFEATED",
            68,
            69
        )
    preview_team = []
    if (
        app.SINGLE_MENU_TRAINER_index
        == 0
    ):
        pass
    elif (
        app.SINGLE_MENU_TRAINER_index
        == 1
    ):
        app.screen.blit(
            get_trainer_sprite(
                app.player_sprite
            ),
            (68, 96)
        )
        if (
            len(app.teams_data) > 0
            and
            app.SINGLE_MENU_TRAINER_selected_team
            is not None
        ):
            selected_team = (
                app.teams_data[
                    app.SINGLE_MENU_TRAINER_selected_team
                ]
            )
            app.font0.draw_text(
                app.screen,
                "-" + selected_team["name"],
                63,
                41
            )
            preview_team = (
                app.SINGLE_MENU_TRAINER_my_team_preview
            )
    else:
        app.screen.blit(
            get_trainer_sprite(
                trainer["sprite"]
            ),
            (68, 96)
        )
        preview_team = (
            app.SINGLE_MENU_TRAINER_preview_team
        )
    show_preview = (
        app.SINGLE_MENU_TRAINER_index == 1
        or
        app.option_omniscient
    )
    if show_preview:
        for i, pokemon in enumerate(
            preview_team
        ):
            column = i % 2
            row = i // 2
            x = 128 + column * 48
            y = row * 48
            app.screen.blit(
                get_display_sprite(
                    pokemon
                ),
                (x, y)
            )

def draw_SINGLE_MENU():

    app.screen.fill(
        COLOR_WHITE
    )

    app.font0.draw_text(
        app.screen,
        "SINGLE PLAYER",
        10,
        10
    )

    options = [
        (
            f"Trainer Battle        "
            f"DEFEATED  "
            f"{get_num_trainer_defeats()}"
        ),
        (
            f"Endless Battle          "
            f"RECORD  "
            f"{get_endless_record()}"
        ),
        (
            f"Defend Gym                "
            f"GYMS  "
            f"{get_num_completed_gyms()}"
        ),
        (
            f"Tournament              "
            f"TITLES  "
            f"{get_num_titles()}"
        )
    ]

    for index, text in enumerate(
        options
    ):

        y = (
            40
            + index
            * 20
        )

        if (
            index
            == app.SINGLE_MENU_index
        ):

            app.screen.blit(
                cursor,
                (
                    10,
                    y
                )
            )

        app.font0.draw_text(
            app.screen,
            text,
            20,
            y
        )

    button_x_label = (
        get_input_label(
            INPUT_BUTTON_X
        )
    )

    button_y_label = (
        get_input_label(
            INPUT_BUTTON_Y
        )
    )

    if app.SINGLE_MENU_reset_confirmation:

        pygame.draw.rect(
            app.screen,
            COLOR_WHITE,
            (
                12,
                44,
                216,
                72
            )
        )

        pygame.draw.rect(
            app.screen,
            COLOR_BLACK,
            (
                12,
                44,
                216,
                72
            ),
            1
        )

        app.font0.draw_text(
            app.screen,
            "RESET ALL SAVE DATA?",
            33,
            54
        )

        app.font0.draw_text(
            app.screen,
            (
                f"{get_input_label(INPUT_CONFIRM)}:"
                "YES  "
                f"{get_input_label(INPUT_CANCEL)}:"
                "NO"
            ),
            41,
            86
        )

        return

    app.font0.draw_text(
        app.screen,
        (
            f"HOLD "
            f"{button_x_label}"
            f"+"
            f"{button_y_label}"
            f" 5 SEC: RESET SAVE"
        ),
        8,
        146
    )

def draw_OPTIONS_MUSIC():
    app.screen.fill(COLOR_WHITE)
    app.font0.draw_text(
        app.screen,
        "MUSIC",
        10, 10
    )
    app.font0.draw_text(
        app.screen,
        "MENU",
        165, 10
    )
    app.font0.draw_text(
        app.screen,
        "BATTLE",
        205, 10
    )
    filenames = sorted(
        app.music_data.keys()
    )
    visible_files = filenames[
        app.OPTIONS_MUSIC_scroll:
        app.OPTIONS_MUSIC_scroll + 8
    ]
    for row, filename in enumerate(visible_files):
        actual_index = app.OPTIONS_MUSIC_scroll + row
        y = 35 + row * 15
        if (
            actual_index
            ==
            app.OPTIONS_MUSIC_index
        ):
            app.screen.blit(
                cursor,
                (
                    5, y
                )
            )
        app.font0.draw_text(
            app.screen,
            filename[:-4],
            20,
            y
        )
        menu_text = (
            "Y"
            if app.music_data[
                filename
            ]["menu"]
            else "N"
        )
        battle_text = (
            "Y"
            if app.music_data[
                filename
            ]["battle"]
            else "N"
        )
        app.font0.draw_text(
            app.screen,
            menu_text,
            175,
            y
        )
        app.font0.draw_text(
            app.screen,
            battle_text,
            215,
            y
        )
        if app.current_music == filename:
            app.font0.draw_text(
                app.screen,
                ">",
                230,
                y
            )

def draw_KEYBOARD():

    app.screen.fill(
        COLOR_WHITE
    )

    if (
        app.KEYBOARD_mode
        == "PLAYER_NAME"
    ):

        title = "PLAYER NAME"

    elif (
        app.KEYBOARD_mode
        == "CREATE_TEAM"
    ):

        title = "NEW TEAM"

    elif (
        app.KEYBOARD_mode
        == "RENAME_TEAM"
    ):

        title = "RENAME TEAM"

    elif (
        app.KEYBOARD_mode
        == "POKEMON_NICKNAME"
    ):

        title = "NICKNAME"

    elif (
        app.KEYBOARD_mode
        == "ONLINE_ROOM_CODE"
    ):

        title = "ROOM CODE"

    else:

        title = "ENTER NAME"

    app.font0.draw_text(
        app.screen,
        title,
        20,
        10
    )

    app.font0.draw_text(
        app.screen,
        app.KEYBOARD_text,
        120,
        10
    )

    pygame.draw.rect(
        app.screen,
        COLOR_BLACK,
        (
            118,
            8,
            80,
            15
        ),
        1
    )

    for row_index, row in enumerate(
        KEYBOARD_GRID
    ):

        for column_index, text in enumerate(
            row
        ):

            if (
                row_index
                == len(
                    KEYBOARD_GRID
                ) - 1
            ):

                x_positions = [
                    40,
                    100,
                    160
                ]

                x = (
                    x_positions[
                        column_index
                    ]
                )

            else:

                x = (
                    40
                    + column_index * 20
                )

            y = (
                30
                + row_index * 20
            )

            if (
                row_index
                == app.KEYBOARD_row
                and
                column_index
                == app.KEYBOARD_column
            ):

                app.screen.blit(
                    cursor,
                    (
                        x - 10,
                        y
                    )
                )

            app.font0.draw_text(
                app.screen,
                text,
                x,
                y
            )

    if (
        app.KEYBOARD_mode
        == "ONLINE_ROOM_CODE"
    ):

        app.font0.draw_text(
            app.screen,
            (
                f"{len(app.KEYBOARD_text)}"
                f"/{ONLINE_ROOM_CODE_LENGTH}"
            ),
            205,
            10
        )

        if (
            app.ONLINE_error
            is not None
        ):

            app.font0.draw_text(
                app.screen,
                app.ONLINE_error,
                5,
                148
            )

def draw_OPTIONS():

    app.screen.fill(
        COLOR_WHITE
    )

    app.font0.draw_text(
        app.screen,
        "OPTIONS",
        10,
        10
    )

    options = [
        (
            "Player Name",
            app.player_name
        ),
        (
            "Player Sprite",
            str(
                app.player_sprite
            )
        ),
        (
            "Music",
            ""
        ),
        (
            "Omniscient",
            (
                "ON"
                if app.option_omniscient
                else "OFF"
            )
        ),
        (
            "Pokemon Animation",
            (
                "ON"
                if app.option_pkmn_animation
                else "OFF"
            )
        ),
        (
            "Fanart",
            (
                "ON"
                if app.option_fanart
                else "OFF"
            )
        ),
        (
            "Music Shuffle",
            (
                "ON"
                if app.option_music_shuffle
                else "OFF"
            )
        ),
        (
            "Player Level Cap",
            app.option_level
        ),
        (
            "Opponent Level Cap",
            app.option_level_npc
        )
    ]

    visible_options = options[
        app.OPTIONS_scroll:
        app.OPTIONS_scroll + 6
    ]

    for row, (
        label,
        value
    ) in enumerate(
        visible_options
    ):

        actual_index = (
            app.OPTIONS_scroll
            + row
        )

        y = (
            40 + row * 20
        )

        if (
            actual_index
            == app.OPTIONS_index
        ):

            app.screen.blit(
                cursor,
                (
                    10,
                    y
                )
            )

        app.font0.draw_text(
            app.screen,
            f"{label}: {value}",
            20,
            y
        )

    app.screen.blit(
        get_trainer_sprite(
            app.player_sprite
        ),
        (
            170,
            30
        )
    )

    app.font0.draw_text(
        app.screen,
        app.player_name,
        170,
        100
    )

def draw_TEAM_SELECT():

    app.screen.fill(
        COLOR_WHITE
    )

    if (
        app.TEAM_SELECT_mode
        == "IMPORT"
    ):

        title = (
            "IMPORT POKEMON"
        )

    elif (
        app.TEAM_SELECT_mode
        == "SAVE"
    ):

        if (
            app.TEAM_SELECT_import_target
            == "ATTACKER"
        ):

            title = (
                "SAVE ATTACKER"
            )

        else:

            title = (
                "SAVE DEFENDER"
            )

    elif (
        app.TEAM_SELECT_mode
        == "TEAMBUILDER"
    ):

        title = (
            "TEAM BUILDER"
        )

    else:

        title = (
            "SELECT TEAM"
        )

    app.font0.draw_text(
        app.screen,
        title,
        10,
        10
    )

    if (
        app.TEAM_SELECT_error
        is not None
    ):

        pygame.draw.rect(
            app.screen,
            COLOR_WHITE,
            (
                2,
                141,
                252,
                18
            )
        )

        app.font0.draw_text(
            app.screen,
            app.TEAM_SELECT_error,
            5,
            145
        )

    visible_teams = (
        app.available_teams[
            app.TEAM_SELECT_scroll:
            app.TEAM_SELECT_scroll + 7
        ]
    )

    for row, team_name in enumerate(
        visible_teams
    ):

        actual_index = (
            app.TEAM_SELECT_scroll
            + row
        )

        y = (
            40 + row * 15
        )

        if (
            actual_index
            == app.TEAM_SELECT_index
        ):

            app.screen.blit(
                cursor,
                (
                    10,
                    y
                )
            )

        app.font0.draw_text(
            app.screen,
            team_name,
            20,
            y
        )

    for index, pokemon in enumerate(
        app.TEAM_SELECT_preview_team
    ):

        column = (
            index % 2
        )

        row = (
            index // 2
        )

        x = (
            105 + column * 64
        )

        y = (
            row * 48
        )

        draw_sprite = True

        if (
            app.TEAM_SELECT_selecting_pokemon
            and
            index
            == app.TEAM_SELECT_pokemon_index
        ):

            draw_sprite = (
                pygame.time.get_ticks()
                // 250
            ) % 2 == 0

        if draw_sprite:

            app.screen.blit(
                get_display_sprite(
                    pokemon
                ),
                (
                    x,
                    y
                )
            )

    if (
        app.TEAM_SELECT_mode
        == "IMPORT"
        and
        app.TEAM_SELECT_selecting_pokemon
    ):

        app.font0.draw_text(
            app.screen,
            "SELECT TO IMPORT",
            5,
            145
        )

    elif (
        app.TEAM_SELECT_mode
        == "SAVE"
        and
        app.TEAM_SELECT_selecting_pokemon
    ):

        app.font0.draw_text(
            app.screen,
            "SELECT TO OVERWRITE",
            5,
            145
        )

    elif (
        app.TEAM_SELECT_mode
        not in (
            "IMPORT",
            "SAVE"
        )
        and
        app.connection_socket
        is not None
        and
        app.player_team
        is not None
    ):

        app.font0.draw_text(
            app.screen,
            "WAITING FOR OPPONENT",
            10,
            145
        )

    if (
        app.TEAM_SELECT_mode
        == "TEAMBUILDER"
        and
        app.TEAM_SELECT_submenu
    ):

        pygame.draw.rect(
            app.screen,
            COLOR_WHITE,
            (
                50,
                25,
                90,
                70
            )
        )

        pygame.draw.rect(
            app.screen,
            COLOR_BLACK,
            (
                50,
                25,
                90,
                70
            ),
            1
        )

        for index, text in enumerate(
            TEAM_BUILDER_ACTIONS
        ):

            y = (
                35 + index * 15
            )

            if (
                index
                == app.TEAM_SELECT_submenu_index
            ):

                app.screen.blit(
                    cursor,
                    (
                        52,
                        y
                    )
                )

            app.font0.draw_text(
                app.screen,
                text,
                65,
                y
            )

def draw_battle_background():

    app.screen.fill(
        COLOR_BLACK
    )

    background_index = (
        app.BATTLE_background_index
    )

    background = (
        get_battle_background(
            background_index
        )
    )

    if background is None:

        return

    background_x = (
        W_SCREEN_LOGICAL
        - W_BATTLE_BACKGROUND
    )

    app.screen.blit(
        background,
        (
            background_x,
            0
        )
    )

def draw_BATTLE_START():

    draw_battle_background()

    if not (
        app.BATTLE_initialized
    ):

        app.font0.draw_text(
            app.screen,
            "WAITING FOR BATTLE...",
            45,
            72
        )

        return

    opponent_sprite_number = (
        app.opponent_sprite
    )

    if opponent_sprite_number is None:

        opponent_sprite_number = 0

    opponent_sprite = (
        get_trainer_sprite(
            opponent_sprite_number
        )
    )

    app.screen.blit(
        opponent_sprite,
        (
            144,
            4
        )
    )

    player_back_sprite = (
        get_trainer_back_sprite(
            app.player_sprite
        )
    )

    if player_back_sprite is not None:

        app.screen.blit(
            player_back_sprite,
            (
                20,
                48
            )
        )

    if battle_frame is not None:

        app.screen.blit(
            battle_frame,
            (
                0,
                H_SCREEN_LOGICAL
                - H_BATTLE_FRAME
            )
        )

    draw_battle_text()

    if (
        app.BATTLE_text_complete
        and
        should_draw_flashing_cursor()
    ):

        app.screen.blit(
            cursor,
            (
                227,
                143
            )
        )

def draw_BATTLE_INTRO_PLAYERS_EXIT():

    draw_battle_background()

    opponent_sprite_number = (
        app.opponent_sprite
    )

    if opponent_sprite_number is None:

        opponent_sprite_number = 0

    opponent_sprite = (
        get_trainer_sprite(
            opponent_sprite_number
        )
    )

    app.screen.blit(
        opponent_sprite,
        (
            int(
                app.BATTLE_INTRO_opponent_x
            ),
            Y_BATTLE_INTRO_OPPONENT_START
        )
    )

    player_back_sprite = (
        get_trainer_back_sprite(
            app.player_sprite,
            app.BATTLE_INTRO_player_frame
        )
    )

    if player_back_sprite is not None:

        app.screen.blit(
            player_back_sprite,
            (
                int(
                    app.BATTLE_INTRO_player_x
                ),
                Y_BATTLE_INTRO_PLAYER_START
            )
        )

    player_pokeball = (
        get_pokeball_sprite(
            NUM_POKEBALL_CLOSED_ROW
        )
    )

    if (
        player_pokeball is not None
        and
        app.BATTLE_INTRO_player_ball_released
    ):

        rotated_pokeball = (
            pygame.transform.rotate(
                player_pokeball,
                -app.BATTLE_INTRO_player_ball_rotation
            )
        )

        rotated_rect = (
            rotated_pokeball.get_rect(
                center=(
                    int(
                        app.BATTLE_INTRO_player_ball_x
                        + player_pokeball.get_width()
                        / 2
                    ),
                    int(
                        app.BATTLE_INTRO_player_ball_y
                        + player_pokeball.get_height()
                        / 2
                    )
                )
            )
        )

        app.screen.blit(
            rotated_pokeball,
            rotated_rect
        )

    opponent_pokeball = (
        get_pokeball_sprite(
            NUM_POKEBALL_CLOSED_ROW
        )
    )

    if opponent_pokeball is not None:

        app.screen.blit(
            opponent_pokeball,
            (
                X_BATTLE_INTRO_OPPONENT_BALL,
                Y_BATTLE_INTRO_OPPONENT_BALL
            )
        )

    if battle_frame is not None:

        app.screen.blit(
            battle_frame,
            (
                0,
                H_SCREEN_LOGICAL
                - H_BATTLE_FRAME
            )
        )

def draw_bar(x,y,value,max_value):
    width = int(value / max_value * 80)
    pygame.draw.rect(
        app.screen,
        COLOR_BLACK,
        (x,y,80,6),
        1
    )
    pygame.draw.rect(
        app.screen,
        COLOR_BLACK,
        (x,y,width,6)
    )

def draw_TEAM_PREVIEW():

    app.screen.fill(
        COLOR_WHITE
    )

    app.font0.draw_text(
        app.screen,
        "YOUR TEAM",
        10,
        10
    )

    if app.option_omniscient:

        app.font0.draw_text(
            app.screen,
            "OPPONENT",
            170,
            10
        )

    for i, pokemon in enumerate(
        app.player_team
    ):

        y = 30 + i * 15

        if (
            app.TEAM_PREVIEW_column
            == 0
            and
            i
            == app.TEAM_PREVIEW_index
        ):

            app.screen.blit(
                cursor,
                (
                    5,
                    y
                )
            )

        if (
            app.player_lead
            == i
        ):

            pygame.draw.rect(
                app.screen,
                COLOR_BLACK,
                (
                    18,
                    y - 1,
                    70,
                    15
                ),
                1
            )

        app.font0.draw_text(
            app.screen,
            pokemon.species_name,
            20,
            y
        )

    if app.option_omniscient:

        for i in range(6):

            y = 30 + i * 15

            if (
                app.TEAM_PREVIEW_column
                == 1
                and
                i
                ==
                app.TEAM_PREVIEW_index
            ):

                app.screen.blit(
                    cursor,
                    (
                        160,
                        y
                    )
                )

            if i < len(
                app.opponent_team
            ):

                opponent = (
                    app.opponent_team[i]
                )

                app.font0.draw_text(
                    app.screen,
                    opponent.species_name,
                    175,
                    y
                )

            else:

                app.font0.draw_text(
                    app.screen,
                    "-----",
                    175,
                    y
                )

    pokemon = None

    if (
        app.TEAM_PREVIEW_column
        == 0
    ):

        pokemon = (
            app.player_team[
                app.TEAM_PREVIEW_index
            ]
        )

    elif (
        app.option_omniscient
        and
        app.TEAM_PREVIEW_index
        <
        len(
            app.opponent_team
        )
    ):

        pokemon = (
            app.opponent_team[
                app.TEAM_PREVIEW_index
            ]
        )

    if pokemon is not None:

        app.screen.blit(
            get_display_sprite(
                pokemon
            ),
            (
                90,
                40
            )
        )

    if (
        app.TEAM_PREVIEW_opponent_ready
    ):

        app.font0.draw_text(
            app.screen,
            "OPPONENT READY",
            10,
            145
        )

def draw_LAN_JOIN():
    app.screen.fill(COLOR_WHITE)
    if app.LAN_JOIN_discovered_host_ip:
        app.font0.draw_text(
            app.screen,
            app.LAN_JOIN_discovered_host_ip,
            40, 80
        )
    status = ("CONNECTED" if app.LAN_JOIN_connected else "SEARCHING...")
    app.font0.draw_text(
        app.screen,
        status,
        40, 40
    )

def draw_LAN_HOST():
    app.screen.fill(COLOR_WHITE)
    status = ("CONNECTED" if app.LAN_HOST_connected else "HOSTING...")
    app.font0.draw_text(
        app.screen,
        status,
        60, 70
    )

def draw_LAN_HOST_JOIN():
    app.screen.fill(COLOR_WHITE)
    app.font0.draw_text(
        app.screen,
        "LAN MULTIPLAYER",
        45, 40
    )
    options =  ("Host Battle",
                "Join Battle"
    )
    for i, option in enumerate(options):
        y = 80 + (i * 20)
        if i == app.LAN_HOST_JOIN_index:
            app.screen.blit(
                cursor,
                (30, y + 3)
            )
        app.font0.draw_text(
            app.screen,
            option,
            45, y
        )

def draw_LAUNCHER_MENU():

    app.screen.fill(
        COLOR_WHITE
    )

    app.font0.draw_text(
        app.screen,
        "Pokemon Battle Simulator",
        30,
        10
    )

    for i, option in enumerate(
        app.LAUNCHER_MENU_options
    ):

        y = (
            30
            + i * 20
        )

        if (
            i
            == app.LAUNCHER_MENU_index
        ):

            app.screen.blit(
                cursor,
                (
                    30,
                    y
                )
            )

        app.font0.draw_text(
            app.screen,
            option,
            45,
            y
        )

    app.screen.blit(
        get_trainer_sprite(
            app.player_sprite
        ),
        (
            170,
            50
        )
    )

    app.font0.draw_text(
        app.screen,
        app.player_name,
        170,
        120
    )

    revision_width = (
        len(
            TEXT_REVISION
        )
        * app.font0.spacing
    )

    app.font0.draw_text(
        app.screen,
        TEXT_REVISION,
        (
            W_SCREEN_LOGICAL
            - revision_width
            - 3
        ),
        146
    )