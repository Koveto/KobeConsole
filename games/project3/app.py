class App:
    def __init__(self):
        self.state = None
        self.previous_state = None
        self.screen = None
        self.font0 = None
        self.connection_socket = None
        self.connection_is_host = None
        self.connection_buffer = ""
        self.connection_send_buffer = b""
        self.connection_pending_packets = []
        self.connection_pending_socket_id = None
        self.player_team = None
        self.opponent_team = None
        self.available_teams = []
        self.teams_data = []
        self.player_name = "KOBE"
        self.player_sprite = 0
        self.pkmn_animation_time = 0
        self.music_data = {}
        self.current_music = None
        self.current_music_mode = None
        self.muted = False
        self.player_lead = None
        self.opponent_lead = None
        self.trainers_data = []
        self.single_battle_mode = None
        self.selected_trainer_data = None
        self.selected_team_data = None
        self.game_mode = None
        self.allow_team_change = True
        self.allow_lead_change = True
        self.pending_opponent_team = None
        self.pending_opponent_trainer = None
        self.battle_result = None
        self.restore_team_select = False
        self.restore_single_menu_trainer = False
        self.endless_active = False
        self.endless_wins = 0
        self.endless_trainer_index = None
        self.tournament_active = False
        self.tournament_round = 0
        self.tournament_current_trainer = None
        self.tournament_quarterfinals = []
        self.tournament_semifinals = []
        self.tournament_finals = []
        self.tournament_champion = None
        self.gyms_data = []
        self.multiplayer_transport = None
        self.opponent_name = None
        self.opponent_sprite = None

        self.option_omniscient = False
        self.option_pkmn_animation = True
        self.option_music_shuffle = False
        self.option_mute = False
        self.option_level = 100
        self.option_level_npc = 100
        self.option_fanart = False

        self.LAUNCHER_MENU_index = 0
        self.LAUNCHER_MENU_options = ("Single Player",
                                      "LAN Multiplayer",
                                      "Online Multiplayer",
                                      "Damage Calculator",
                                      "Team Builder",
                                      "Options")
        
        self.LAN_HOST_JOIN_index = None

        self.LAN_HOST_last_broadcast_time = None
        self.LAN_HOST_ip_address = None
        self.LAN_HOST_server_socket = None
        self.LAN_HOST_client_socket = None
        self.LAN_HOST_connected = None
        self.LAN_HOST_is_host = None

        self.LAN_JOIN_discovery_socket = None
        self.LAN_JOIN_discovered_host_ip = None
        self.LAN_JOIN_connected = None
        self.LAN_JOIN_client_socket = None
        self.LAN_JOIN_is_host = None

        self.TEAM_PREVIEW_opponent_team = None
        self.TEAM_PREVIEW_ready_sent = None
        self.TEAM_PREVIEW_opponent_ready = None
        self.TEAM_PREVIEW_return_state = None
        self.TEAM_PREVIEW_index = 0
        self.TEAM_PREVIEW_column = 0

        self.TEAM_SELECT_team_sent = False
        self.TEAM_SELECT_opponent_team = None
        self.TEAM_SELECT_error = None
        self.TEAM_SELECT_index = 0
        self.TEAM_SELECT_scroll = 0
        self.TEAM_SELECT_preview_team = []
        self.TEAM_SELECT_mode = "BATTLE"
        self.TEAM_SELECT_selecting_pokemon = False
        self.TEAM_SELECT_pokemon_index = 0
        self.TEAM_SELECT_import_target = None
        self.TEAM_SELECT_return_state = None
        self.TEAM_SELECT_submenu = False
        self.TEAM_SELECT_submenu_index = 0
        self.TEAM_SELECT_restore_index = None
        self.TEAM_SELECT_restore_scroll = None
        self.TEAM_SELECT_pending_mode = None
        self.TEAM_SELECT_pending_return_state = None
        self.TEAM_SELECT_pending_target = None

        self.OPTIONS_index = 0
        self.OPTIONS_editing_name = False
        self.OPTIONS_scroll = 0

        self.KEYBOARD_row = 0
        self.KEYBOARD_column = 0
        self.KEYBOARD_text = ""
        self.KEYBOARD_mode = "PLAYER_NAME"
        self.KEYBOARD_return_state = None
        self.KEYBOARD_team_index = None
        self.KEYBOARD_pokemon = None

        self.OPTIONS_MUSIC_index = 0
        self.OPTIONS_MUSIC_scroll = 0
        self.OPTIONS_MUSIC_hold_direction = None
        self.OPTIONS_MUSIC_hold_start_time = 0
        self.OPTIONS_MUSIC_repeat_time = 0

        self.SINGLE_MENU_index = 0
        self.SINGLE_MENU_options = (
            "Trainer Battle",
            "Endless Battle",
            "Defend Gym",
            "Tournament"
        )
        self.SINGLE_MENU_reset_hold_start_time = 0
        self.SINGLE_MENU_reset_confirmation = False
        self.SINGLE_MENU_reset_complete = False

        self.SINGLE_MENU_TRAINER_index = 0
        self.SINGLE_MENU_TRAINER_options = (
            "Random Team",
            "My Team",
            "Trainer"
        )
        self.SINGLE_MENU_TRAINER_selected_trainer = 0
        self.SINGLE_MENU_TRAINER_selected_team = 0
        self.SINGLE_MENU_TRAINER_preview_team = []
        self.SINGLE_MENU_TRAINER_my_team_preview = []
        self.SINGLE_MENU_TRAINER_hold_direction = 0
        self.SINGLE_MENU_TRAINER_hold_start_time = 0
        self.SINGLE_MENU_TRAINER_repeat_time = 0
        self.SINGLE_MENU_TRAINER_browsing = False
        
        self.SINGLE_DEFEND_GYM_index = 0
        self.SINGLE_DEFEND_GYM_scroll = 0
        self.SINGLE_DEFEND_GYM_trainer_index = 0
        self.SINGLE_DEFEND_GYM_selected_gym = None
        self.SINGLE_DEFEND_GYM_selected_type = None
        self.SINGLE_DEFEND_GYM_selected_trainer = None
        self.SINGLE_DEFEND_GYM_trainer_indices = {}

        self.DAMAGE_CALCULATOR_attacker = None
        self.DAMAGE_CALCULATOR_defender = None
        self.DAMAGE_CALCULATOR_index = 0
        self.DAMAGE_CALCULATOR_column = 1

        self.PKMN_INFO_pokemon = None
        self.PKMN_INFO_editable = False
        self.PKMN_INFO_species = False
        self.PKMN_INFO_index = 0
        self.PKMN_INFO_source = None
        self.PKMN_INFO_return_state = None
        self.PKMN_INFO_team_index = None
        self.PKMN_INFO_pokemon_index = None
        self.PKMN_INFO_mode = "MAIN"
        self.PKMN_INFO_ev_index = 0
        self.PKMN_INFO_error = None
        self.PKMN_INFO_ev_hold_direction = 0
        self.PKMN_INFO_ev_hold_start_time = 0
        self.PKMN_INFO_ev_repeat_time = 0
        self.PKMN_INFO_info_mode = "ACTUAL"
        self.PKMN_INFO_stats_index = 0
        self.PKMN_INFO_move_index = 0
        self.PKMN_INFO_learnset_index = 0
        self.PKMN_INFO_selecting_move = False
        self.PKMN_INFO_pending_request = None

        self.SPECIES_EDIT_pokemon = None
        self.SPECIES_EDIT_return_state = None
        self.SPECIES_EDIT_species_list = []
        self.SPECIES_EDIT_index = 0
        self.SPECIES_EDIT_scroll_row = 0
        self.SPECIES_EDIT_columns = 3
        self.SPECIES_EDIT_visible_rows = 2
        self.SPECIES_EDIT_sort_mode = (
            "DEXNO"
        )
        self.SPECIES_EDIT_type_filter = None
        self.SPECIES_EDIT_stat_sort = None
        self.SPECIES_EDIT_dex_mode = False
        self.SPECIES_EDIT_dex_digits = [
            0,
            0,
            1
        ]
        self.SPECIES_EDIT_dex_digit_index = 0
        self.SPECIES_EDIT_error = None
        self.SPECIES_EDIT_pending_request = None
        self.SPECIES_EDIT_preview_pokemon = []
        self.SPECIES_EDIT_hold_direction = None
        self.SPECIES_EDIT_hold_start_time = 0
        self.SPECIES_EDIT_repeat_time = 0

        self.ONLINE_connection_socket = None
        self.ONLINE_connected = False
        self.ONLINE_matched = False
        self.ONLINE_is_host = False
        self.ONLINE_room_code = ""
        self.ONLINE_error = None
        self.ONLINE_status = None
        self.ONLINE_pending_mode = None
        self.ONLINE_join_code = ""

        self.ONLINE_MENU_index = 0

        self.ONLINE_JOIN_entering_code = False
        self.ONLINE_JOIN_connect_requested = False

        self.BATTLE_background_index = None
        self.BATTLE_initialized = False
        self.BATTLE_init_sent = False

        self.BATTLE_ai_last_action_was_voluntary_switch = False
        self.BATTLE_AI_DEBUG_visible = False
        self.BATTLE_AI_DEBUG_analysis = None
        self.BATTLE_AI_DEBUG_page = 0
        self.BATTLE_AI_DEBUG_combo_was_held = False
        self.BATTLE_AI_DEBUG_page_direction = 0
        self.BATTLE_AI_DEBUG_page_hold_start_time = 0
        self.BATTLE_AI_DEBUG_page_changed = False

        self.BATTLE_text = ""
        self.BATTLE_text_visible_characters = 0
        self.BATTLE_text_last_time = 0
        self.BATTLE_text_complete = False

        self.BATTLE_advance_requested = False

        self.BATTLE_player_pending_action = None
        self.BATTLE_opponent_pending_action = None

        self.BATTLE_turn_resolution = None
        self.BATTLE_turn_actions = []

        self.BATTLE_turn_events = []
        self.BATTLE_turn_event_index = 0
        self.BATTLE_resolution_ready = False

        self.BATTLE_current_event = None
        self.BATTLE_event_start_time = 0

        self.BATTLE_revealed_opponent_indices = set()
        self.BATTLE_revealed_opponent_moves = {}

        self.BATTLE_move_text_hold_start_time = 0
        self.BATTLE_faint_text_hold_start_time = 0

        self.BATTLE_animation_phase = None

        self.BATTLE_player_offset_x = 0
        self.BATTLE_player_offset_y = 0

        self.BATTLE_opponent_offset_x = 0
        self.BATTLE_opponent_offset_y = 0

        self.BATTLE_flash_alpha = 0
        self.BATTLE_flash_color = (
            255,
            255,
            255
        )

        self.BATTLE_displayed_player_hp = 0
        self.BATTLE_displayed_opponent_hp = 0

        self.BATTLE_damage_target_side = None
        self.BATTLE_damage_hp_before = 0
        self.BATTLE_damage_hp_after = 0

        self.BATTLE_damage_blink_visible = True
        self.BATTLE_damage_drain_start_time = 0
        self.BATTLE_damage_end_hold_start_time = 0
        
        self.BATTLE_force_switch_side = None
        self.BATTLE_force_switch_fainted_index = None

        self.BATTLE_FORCE_SWITCH_index = 0
        self.BATTLE_FORCE_SWITCH_error = None

        self.BATTLE_switch_side = None
        self.BATTLE_switch_from_index = None
        self.BATTLE_switch_to_index = None

        self.BATTLE_switch_phase = None
        self.BATTLE_switch_phase_start_time = 0

        self.BATTLE_switch_opponent_ball_visible = False
        self.BATTLE_switch_opponent_ball_row = 0
        self.BATTLE_switch_opponent_ball_y = 54

        self.BATTLE_switch_opponent_pokemon_alpha = 255
        self.BATTLE_switch_opponent_pokemon_scale = 1.0

        self.BATTLE_waiting_reason = None
        self.BATTLE_outcome = None

        self.BATTLE_INTRO_start_time = 0

        self.BATTLE_INTRO_player_x = 0
        self.BATTLE_INTRO_opponent_x = 0
        self.BATTLE_INTRO_player_frame = 0

        self.BATTLE_INTRO_player_ball_x = 0
        self.BATTLE_INTRO_player_ball_y = 0

        self.BATTLE_INTRO_player_ball_released = False

        self.BATTLE_INTRO_player_ball_release_x = 0
        self.BATTLE_INTRO_player_ball_release_y = 0

        self.BATTLE_INTRO_player_ball_start_x = 0
        self.BATTLE_INTRO_player_ball_start_y = 0

        self.BATTLE_INTRO_player_ball_throw_start_time = 0
        self.BATTLE_INTRO_player_ball_rotation = 0

        self.BATTLE_INTRO_player_pokemon_y = 0
        self.BATTLE_INTRO_pokemon_appear_start_time = 0

        self.BATTLE_INTRO_opponent_ball_row = 0
        self.BATTLE_INTRO_opponent_pokemon_alpha = 0
        self.BATTLE_INTRO_opponent_ball_visible = True

        self.BATTLE_COMMAND_row = 0
        self.BATTLE_COMMAND_column = 0

        self.BATTLE_MOVE_SELECT_index = 0
        self.BATTLE_MOVE_SELECT_show_info = False

        self.BATTLE_POKEMON_SELECT_index = 0
        self.BATTLE_POKEMON_SELECT_error = None

        self.BATTLE_INFO_SELECT_row = 0
        self.BATTLE_INFO_SELECT_column = 0
        self.BATTLE_INFO_SELECT_section = (
            "DETAILS"
        )

        self.BATTLE_DETAILS_side = "SIDE_0"

        self.BATTLE_DETAILS_pokemon_index = 0
        self.BATTLE_DETAILS_lines = []

        self.BATTLE_DETAILS_index = 0
        self.BATTLE_DETAILS_scroll = 0
        self.BATTLE_DETAILS_visible_count = 7

        self.BATTLE_DETAILS_return_state = 32
        
        self.DAMAGE_CALCULATOR_battle_mode = False
        self.DAMAGE_CALCULATOR_return_state = None

        self.BATTLE_CALCULATOR_SELECT_row = 0
        self.BATTLE_CALCULATOR_SELECT_column = 0
        self.BATTLE_CALCULATOR_SELECT_target = None

        self.BATTLE_END_index = 0
        self.BATTLE_END_initialized = False

        self.BATTLE_rematch_local_choice = None
        self.BATTLE_rematch_remote_choice = None
        self.BATTLE_rematch_decision_sent = False



app = App()