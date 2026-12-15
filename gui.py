import pygame

from config import (ROWS, COLS, EMPTY, PLAYER1, PLAYER2, HEURISTICS,
                    DEPTH_OPTIONS, DEFAULT_DEPTH, DEFAULT_HEURISTIC)
from play import Play


WIDTH = 1300
HEIGHT = 760
CELL = 80
BOARD_X = 40
BOARD_Y = 110

BACKGROUND = (30, 35, 45)
PANEL = (45, 52, 65)
BUTTON = (70, 85, 105)
SELECTED = (45, 125, 175)
DISABLED = (75, 75, 80)
ACCENT = (100, 190, 220)
GOOD = (75, 170, 105)
UI_TEXT = (235, 240, 245)

BOARD_BLUE = (30, 70, 160)
RED = (220, 50, 50)
YELLOW = (240, 200, 40)


def draw_text(screen, text, position, font, color=UI_TEXT, center=False):
    image = font.render(str(text), True, color)
    rect = image.get_rect()
    if center:
        rect.center = position
    else:
        rect.topleft = position
    screen.blit(image, rect)
    return rect


def draw_button(screen, rect, text, font, selected=False, disabled=False):
    color = BUTTON
    if selected:
        color = SELECTED
    if disabled:
        color = DISABLED
    pygame.draw.rect(screen, color, rect, border_radius=8)
    pygame.draw.rect(screen, ACCENT, rect, 1, border_radius=8)
    draw_text(screen, text, rect.center, font, center=True)


def draw_table(screen, history, x, y, max_rows=8, row_height=27):
    headers = ["Mode", "Red (P1)", "Yellow (P2)", "Winner", "Moves",
               "Nodes R / Y", "Time (s) R / Y"]
    widths = [90, 75, 82, 65, 48, 120, 145]
    header_font = pygame.font.SysFont(None, 18)
    row_font = pygame.font.SysFont(None, 17)
    table_width = 0
    column = 0
    while column < len(widths):
        table_width += widths[column]
        column += 1
    pygame.draw.rect(screen, PANEL, (x, y, table_width, row_height))
    current_x = x
    column = 0
    for header in headers:
        draw_text(screen, header, (current_x + 4, y + 5), header_font, ACCENT)
        current_x += widths[column]
        column += 1

    start_y = y + row_height
    visible_history = history[-max_rows:] if max_rows > 0 else []
    row_index = 0
    while row_index < len(visible_history):
        record = visible_history[row_index]
        row_y = start_y + row_index * row_height
        row_color = SELECTED if row_index == len(visible_history) - 1 else BACKGROUND
        pygame.draw.rect(screen, row_color, (x, row_y, table_width, row_height))

        if record["winner"] == PLAYER1:
            winner_text = "Red"
        elif record["winner"] == PLAYER2:
            winner_text = "Yellow"
        else:
            winner_text = "Draw"

        nodes_text = "-"
        times_text = "-"
        if record["p1"] != "Human" and record["p2"] != "Human":
            nodes_text = "{} / {}".format(record["nodes1"], record["nodes2"])
            times_text = "{:.2f} / {:.2f}".format(record["time1"], record["time2"])
        elif record["p1"] != "Human":
            nodes_text = "{} / -".format(record["nodes1"])
            times_text = "{:.2f} / -".format(record["time1"])
        elif record["p2"] != "Human":
            nodes_text = "- / {}".format(record["nodes2"])
            times_text = "- / {:.2f}".format(record["time2"])

        values = [record["mode"], record["p1"], record["p2"], winner_text,
                  str(record["moves"]), nodes_text, times_text]
        current_x = x
        column = 0
        while column < len(values):
            draw_text(screen, values[column], (current_x + 4, row_y + 6),
                      row_font)
            current_x += widths[column]
            column += 1
        row_index += 1


def make_record(play, mode):
    agent1 = play.agents[PLAYER1]
    agent2 = play.agents[PLAYER2]
    if agent1 is None:
        player1_text = "Human"
    else:
        player1_text = "{} d{}".format(agent1["heuristic"], agent1["depth"])
    if agent2 is None:
        player2_text = "Human"
    else:
        player2_text = "{} d{}".format(agent2["heuristic"], agent2["depth"])
    return {
        "mode": mode,
        "p1": player1_text,
        "p2": player2_text,
        "winner": play.winner,
        "moves": len(play.moves),
        "nodes1": play.nodes[PLAYER1],
        "nodes2": play.nodes[PLAYER2],
        "time1": play.time[PLAYER1],
        "time2": play.time[PLAYER2],
    }


def draw_board(screen, board, hover_col=None, last_move=None,
               winning_cells=None, ghost_piece=None):
    if hasattr(board, "board"):
        board_state = board.board
    else:
        board_state = board
    board_rect = pygame.Rect(BOARD_X, BOARD_Y, COLS * CELL, ROWS * CELL)
    pygame.draw.rect(screen, BOARD_BLUE, board_rect, border_radius=18)

    row = 0
    while row < ROWS:
        col = 0
        while col < COLS:
            value = board_state[row][col]
            if value == PLAYER1:
                color = RED
            elif value == PLAYER2:
                color = YELLOW
            else:
                color = BACKGROUND
            center = (BOARD_X + col * CELL + CELL // 2,
                      BOARD_Y + row * CELL + CELL // 2)
            pygame.draw.circle(screen, color, center, CELL // 2 - 7)
            col += 1
        row += 1

    if last_move is not None:
        last_row = last_move[1]
        last_col = last_move[2]
        center = (BOARD_X + last_col * CELL + CELL // 2,
                  BOARD_Y + last_row * CELL + CELL // 2)
        pygame.draw.circle(screen, UI_TEXT, center, CELL // 2 - 3, 3)

    if winning_cells is not None:
        for cell in winning_cells:
            win_row = cell[0]
            win_col = cell[1]
            center = (BOARD_X + win_col * CELL + CELL // 2,
                      BOARD_Y + win_row * CELL + CELL // 2)
            pygame.draw.circle(screen, UI_TEXT, center, CELL // 2 - 3, 3)

    if hover_col is not None and ghost_piece is not None:
        if ghost_piece == PLAYER1:
            ghost_color = RED
        else:
            ghost_color = YELLOW
        ghost_center = (BOARD_X + hover_col * CELL + CELL // 2,
                        BOARD_Y - CELL // 2)
        pygame.draw.circle(screen, ghost_color, ghost_center, CELL // 2 - 7)
        pygame.draw.circle(screen, UI_TEXT, ghost_center, CELL // 2 - 7, 2)


def column_from_x(x):
    if x < BOARD_X or x >= BOARD_X + COLS * CELL:
        return None
    return (x - BOARD_X) // CELL


def find_winning_cells(board, piece):
    directions = [(0, 1), (1, 0), (1, 1), (1, -1)]
    row = 0
    while row < ROWS:
        col = 0
        while col < COLS:
            if board.board[row][col] == piece:
                direction_index = 0
                while direction_index < len(directions):
                    row_step = directions[direction_index][0]
                    col_step = directions[direction_index][1]
                    end_row = row + row_step * 3
                    end_col = col + col_step * 3
                    if (end_row >= 0 and end_row < ROWS and
                            end_col >= 0 and end_col < COLS):
                        cells = []
                        match = True
                        step = 0
                        while step < 4:
                            check_row = row + row_step * step
                            check_col = col + col_step * step
                            if board.board[check_row][check_col] != piece:
                                match = False
                            cells.append((check_row, check_col))
                            step += 1
                        if match:
                            return cells
                    direction_index += 1
            col += 1
        row += 1
    return []


def _default_settings():
    return {
        "mode": "Human vs AI",
        "heuristic": DEFAULT_HEURISTIC,
        "depth": DEFAULT_DEPTH,
        "human_first": True,
        "ai1_heuristic": DEFAULT_HEURISTIC,
        "ai1_depth": DEFAULT_DEPTH,
        "ai2_heuristic": "H2",
        "ai2_depth": DEFAULT_DEPTH,
        "speed": "Normal",
    }


def _empty_matrix():
    matrix = []
    row = 0
    while row < ROWS:
        values = []
        col = 0
        while col < COLS:
            values.append(EMPTY)
            col += 1
        matrix.append(values)
        row += 1
    return matrix


def _fill_missing_settings(settings):
    defaults = _default_settings()
    for key in defaults:
        if key not in settings:
            settings[key] = defaults[key]


def _draw_option_buttons(screen, fonts, buttons, key_prefix, options,
                         selected_value, y, x=650, button_width=70):
    draw_text(screen, "Heuristic", (x, y - 22), fonts["small"], ACCENT)
    option_index = 0
    while option_index < len(options):
        option = options[option_index]
        rect = pygame.Rect(x + option_index * (button_width + 8), y,
                           button_width, 32)
        draw_button(screen, rect, option, fonts["small"],
                    selected=(option == selected_value))
        buttons[key_prefix + option] = rect
        option_index += 1


def _draw_depth_buttons(screen, fonts, buttons, key_prefix, selected_value,
                        y, x=990, button_width=48):
    draw_text(screen, "Depth", (x, y - 22), fonts["small"], ACCENT)
    option_index = 0
    while option_index < len(DEPTH_OPTIONS):
        depth = DEPTH_OPTIONS[option_index]
        rect = pygame.Rect(x + option_index * (button_width + 7), y,
                           button_width, 32)
        draw_button(screen, rect, str(depth), fonts["small"],
                    selected=(depth == selected_value))
        buttons[key_prefix + str(depth)] = rect
        option_index += 1


def draw_menu(screen, fonts, settings, history):
    _fill_missing_settings(settings)
    screen.fill(BACKGROUND)
    pygame.draw.rect(screen, PANEL, (620, 0, WIDTH - 620, HEIGHT))
    draw_text(screen, "Connect Four", (320, 48), fonts["title"], center=True)
    draw_text(screen, "Choose a mode and start playing",
              (320, 82), fonts["small"], ACCENT, center=True)
    draw_board(screen, _empty_matrix())
    draw_text(screen, "Game settings", (650, 22), fonts["heading"], center=False)

    buttons = {}
    mode_human = pygame.Rect(650, 58, 285, 36)
    mode_ai = pygame.Rect(945, 58, 285, 36)
    draw_button(screen, mode_human, "Human vs AI", fonts["normal"],
                selected=(settings["mode"] == "Human vs AI"))
    draw_button(screen, mode_ai, "AI vs AI", fonts["normal"],
                selected=(settings["mode"] == "AI vs AI"))
    buttons["mode_human"] = mode_human
    buttons["mode_ai"] = mode_ai

    if settings["mode"] == "Human vs AI":
        _draw_option_buttons(screen, fonts, buttons, "heuristic_",
                             ["H1", "H2", "H3"], settings["heuristic"], 124)
        description = HEURISTICS.get(settings["heuristic"], "")
        draw_text(screen, description, (650, 163), fonts["small"], UI_TEXT)
        _draw_depth_buttons(screen, fonts, buttons, "depth_",
                            settings["depth"], 124, x=990)
        draw_text(screen, "Who plays first?", (650, 205),
                  fonts["small"], ACCENT)
        human_first = pygame.Rect(650, 226, 180, 34)
        ai_first = pygame.Rect(838, 226, 180, 34)
        draw_button(screen, human_first, "Human first", fonts["small"],
                    selected=settings["human_first"])
        draw_button(screen, ai_first, "AI first", fonts["small"],
                    selected=not settings["human_first"])
        buttons["human_first"] = human_first
        buttons["ai_first"] = ai_first
    else:
        draw_text(screen, "AI 1 (Red)", (880, 102), fonts["small"], RED)
        _draw_option_buttons(screen, fonts, buttons, "ai1_heuristic_",
                             ["H1", "H2", "H3"],
                             settings["ai1_heuristic"], 124)
        _draw_depth_buttons(screen, fonts, buttons, "ai1_depth_",
                            settings["ai1_depth"], 124, x=990)

        draw_text(screen, "AI 2 (Yellow)", (880, 174), fonts["small"], YELLOW)
        _draw_option_buttons(screen, fonts, buttons, "ai2_heuristic_",
                             ["H1", "H2", "H3"],
                             settings["ai2_heuristic"], 196)
        _draw_depth_buttons(screen, fonts, buttons, "ai2_depth_",
                            settings["ai2_depth"], 196, x=990)

        draw_text(screen, "Speed", (650, 244), fonts["small"], ACCENT)
        speeds = ["Fast", "Normal", "Slow"]
        speed_index = 0
        while speed_index < len(speeds):
            speed = speeds[speed_index]
            rect = pygame.Rect(650 + speed_index * 105, 264, 96, 32)
            draw_button(screen, rect, speed, fonts["small"],
                        selected=(settings["speed"] == speed))
            buttons["speed_" + speed] = rect
            speed_index += 1

    start_rect = pygame.Rect(650, 306, 180, 40)
    quit_rect = pygame.Rect(840, 306, 140, 40)
    draw_button(screen, start_rect, "Start", fonts["normal"], selected=True)
    draw_button(screen, quit_rect, "Quit", fonts["normal"])
    buttons["start"] = start_rect
    buttons["quit"] = quit_rect

    draw_text(screen, "Session games", (650, 365), fonts["heading"])
    draw_table(screen, history, 650, 394, max_rows=5, row_height=25)
    return buttons


def start_game(settings):
    _fill_missing_settings(settings)
    if settings["mode"] == "Human vs AI":
        agent = {
            "heuristic": settings["heuristic"],
            "depth": settings["depth"],
        }
        if settings["human_first"]:
            return Play(None, agent)
        return Play(agent, None)

    agent1 = {
        "heuristic": settings["ai1_heuristic"],
        "depth": settings["ai1_depth"],
    }
    agent2 = {
        "heuristic": settings["ai2_heuristic"],
        "depth": settings["ai2_depth"],
    }
    return Play(agent1, agent2)


def _player_description(agent):
    if agent is None:
        return "Human"
    return "{} (depth {})".format(agent["heuristic"], agent["depth"])


def draw_game(screen, fonts, play, hover_col, history=None, settings=None):
    if history is None:
        history = []
    if settings is None:
        settings = _default_settings()

    screen.fill(BACKGROUND)
    pygame.draw.rect(screen, PANEL, (620, 0, WIDTH - 620, HEIGHT))

    winning_cells = []
    last_move = None
    if len(play.moves) > 0:
        last_move = play.moves[-1]
    if play.over and play.winner != 0:
        winning_cells = find_winning_cells(play.board, play.winner)
    ghost_piece = None
    if not play.over and play.isHumanTurn():
        ghost_piece = play.current
    draw_board(screen, play.board, hover_col, last_move,
               winning_cells, ghost_piece)

    if play.over:
        if play.winner == PLAYER1:
            status = "Red wins!"
            status_color = RED
        elif play.winner == PLAYER2:
            status = "Yellow wins!"
            status_color = YELLOW
        else:
            status = "Draw"
            status_color = GOOD
    elif play.isHumanTurn():
        status = "Your turn"
        status_color = GOOD
    else:
        agent = play.agents[play.current]
        status = "AI ({}, depth {}) is thinking...".format(
            agent["heuristic"], agent["depth"])
        status_color = ACCENT
    draw_text(screen, status, (950, 38), fonts["heading"], status_color,
              center=True)

    agent1 = play.agents[PLAYER1]
    agent2 = play.agents[PLAYER2]
    draw_text(screen, "Players", (650, 82), fonts["normal"], ACCENT)
    draw_text(screen, "Red: " + _player_description(agent1),
              (650, 112), fonts["normal"], RED)
    draw_text(screen, "Yellow: " + _player_description(agent2),
              (650, 142), fonts["normal"], YELLOW)
    draw_text(screen, "Moves: {}".format(len(play.moves)),
              (650, 186), fonts["normal"])

    if agent1 is None:
        red_nodes = "-"
        red_time = "-"
    else:
        red_nodes = str(play.nodes[PLAYER1])
        red_time = "{:.2f} s".format(play.time[PLAYER1])
    if agent2 is None:
        yellow_nodes = "-"
        yellow_time = "-"
    else:
        yellow_nodes = str(play.nodes[PLAYER2])
        yellow_time = "{:.2f} s".format(play.time[PLAYER2])
    draw_text(screen, "Red AI: {} nodes, {}".format(red_nodes, red_time),
              (650, 218), fonts["small"], UI_TEXT)
    draw_text(screen, "Yellow AI: {} nodes, {}".format(yellow_nodes,
                                                       yellow_time),
              (650, 242), fonts["small"], UI_TEXT)

    buttons = {}
    if play.over:
        rematch = pygame.Rect(650, 278, 145, 38)
        new_game = pygame.Rect(805, 278, 145, 38)
        clear_table = pygame.Rect(960, 278, 145, 38)
        quit_button = pygame.Rect(1115, 278, 115, 38)
        draw_button(screen, rematch, "Rematch", fonts["small"])
        draw_button(screen, new_game, "New game", fonts["small"])
        draw_button(screen, clear_table, "Clear table", fonts["small"])
        draw_button(screen, quit_button, "Quit", fonts["small"])
        buttons["rematch"] = rematch
        buttons["new_game"] = new_game
        buttons["clear_table"] = clear_table
        buttons["quit"] = quit_button
        table_y = 356
    else:
        menu_button = pygame.Rect(650, 278, 145, 38)
        draw_button(screen, menu_button, "Menu", fonts["small"])
        buttons["menu"] = menu_button
        table_y = 356

    draw_text(screen, "Session games", (650, table_y - 27),
              fonts["normal"], ACCENT)
    draw_table(screen, history, 650, table_y, max_rows=8, row_height=25)
    return buttons


def _ai_delay(settings):
    if settings["mode"] != "AI vs AI":
        return 300
    if settings["speed"] == "Fast":
        return 100
    if settings["speed"] == "Slow":
        return 1000
    return 500


def run_app():
    pygame.init()
    screen = pygame.display.set_mode((WIDTH, HEIGHT))
    pygame.display.set_caption("Connect Four")
    clock = pygame.time.Clock()
    fonts = {
        "title": pygame.font.SysFont(None, 52),
        "heading": pygame.font.SysFont(None, 30),
        "normal": pygame.font.SysFont(None, 25),
        "small": pygame.font.SysFont(None, 21),
    }
    settings = _default_settings()
    history = []
    current_screen = "menu"
    play = None
    record_added = False
    ai_started_at = None
    running = True

    while running:
        mouse_x, mouse_y = pygame.mouse.get_pos()
        hover_col = column_from_x(mouse_x)
        if current_screen == "menu":
            buttons = draw_menu(screen, fonts, settings, history)
        else:
            buttons = draw_game(screen, fonts, play, hover_col, history,
                                settings)
        pygame.display.flip()

        if current_screen == "game" and play.over and not record_added:
            history.append(make_record(play, settings["mode"]))
            record_added = True

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
            elif event.type == pygame.KEYDOWN and event.key == pygame.K_ESCAPE:
                running = False
            elif event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
                if current_screen == "menu":
                    if buttons["mode_human"].collidepoint(event.pos):
                        settings["mode"] = "Human vs AI"
                    elif buttons["mode_ai"].collidepoint(event.pos):
                        settings["mode"] = "AI vs AI"
                    elif buttons["start"].collidepoint(event.pos):
                        play = start_game(settings)
                        current_screen = "game"
                        record_added = False
                        ai_started_at = None
                    elif buttons["quit"].collidepoint(event.pos):
                        running = False
                    else:
                        for heuristic in ["H1", "H2", "H3"]:
                            key = "heuristic_" + heuristic
                            if key in buttons and buttons[key].collidepoint(event.pos):
                                settings["heuristic"] = heuristic
                            key = "ai1_heuristic_" + heuristic
                            if key in buttons and buttons[key].collidepoint(event.pos):
                                settings["ai1_heuristic"] = heuristic
                            key = "ai2_heuristic_" + heuristic
                            if key in buttons and buttons[key].collidepoint(event.pos):
                                settings["ai2_heuristic"] = heuristic
                        for depth in DEPTH_OPTIONS:
                            key = "depth_" + str(depth)
                            if key in buttons and buttons[key].collidepoint(event.pos):
                                settings["depth"] = depth
                            key = "ai1_depth_" + str(depth)
                            if key in buttons and buttons[key].collidepoint(event.pos):
                                settings["ai1_depth"] = depth
                            key = "ai2_depth_" + str(depth)
                            if key in buttons and buttons[key].collidepoint(event.pos):
                                settings["ai2_depth"] = depth
                        if "human_first" in buttons and buttons["human_first"].collidepoint(event.pos):
                            settings["human_first"] = True
                        elif "ai_first" in buttons and buttons["ai_first"].collidepoint(event.pos):
                            settings["human_first"] = False
                        for speed in ["Fast", "Normal", "Slow"]:
                            key = "speed_" + speed
                            if key in buttons and buttons[key].collidepoint(event.pos):
                                settings["speed"] = speed
                elif play.over:
                    if buttons["rematch"].collidepoint(event.pos):
                        play = start_game(settings)
                        record_added = False
                        ai_started_at = None
                    elif buttons["new_game"].collidepoint(event.pos):
                        current_screen = "menu"
                        ai_started_at = None
                    elif buttons["clear_table"].collidepoint(event.pos):
                        history.clear()
                    elif buttons["quit"].collidepoint(event.pos):
                        running = False
                elif buttons["menu"].collidepoint(event.pos):
                    current_screen = "menu"
                    ai_started_at = None
                elif play.isHumanTurn():
                    col = column_from_x(event.pos[0])
                    if col is not None:
                        play.humanTurn(col)
                        ai_started_at = None

        if current_screen == "game" and not play.over and not play.isHumanTurn():
            if ai_started_at is None:
                ai_started_at = pygame.time.get_ticks()
            elif pygame.time.get_ticks() - ai_started_at >= _ai_delay(settings):
                play.computerTurn()
                ai_started_at = None
        elif current_screen == "game" and not play.over:
            ai_started_at = None

        clock.tick(60)

    pygame.quit()
