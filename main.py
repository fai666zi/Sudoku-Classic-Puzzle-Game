import pygame
from constants import *
from board import Board
from generator import generate_board
from solver import solve

# -------------------------------
# Professional Name Input
# -------------------------------
def get_player_name(win):
    clock = pygame.time.Clock()
    name = ""
    active = True

    while active:
        win.fill(BG_COLOR)
        # Title
        title = FONT.render("Welcome to Sudoku!", True, BLUE)
        win.blit(title, (WIDTH//2 - title.get_width()//2, HEIGHT//4))

        prompt = FONT_SMALL.render("Enter your name and press Enter:", True, BLACK)
        win.blit(prompt, (WIDTH//2 - prompt.get_width()//2, HEIGHT//2 - 50))

        # Render typed name
        text_surface = FONT.render(name, True, BLUE)
        win.blit(text_surface, (WIDTH//2 - text_surface.get_width()//2, HEIGHT//2))

        pygame.display.update()
        clock.tick(30)

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                exit()
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_RETURN:
                    active = False
                    if name.strip() == "":
                        name = "Player"
                    return name
                elif event.key == pygame.K_BACKSPACE:
                    name = name[:-1]
                else:
                    if len(name) < 12:
                        name += event.unicode

# -------------------------------
# Rules Screen
# -------------------------------
def show_rules(win):
    clock = pygame.time.Clock()
    active = True

    rules = [
        "Sudoku Rules:",
        "1. Each row must contain numbers 1-9 without repetition.",
        "2. Each column must contain numbers 1-9 without repetition.",
        "3. Each 3x3 box must contain numbers 1-9 without repetition.",
        "4. You can make max 30 wrong entries (strikes).",
        "Press ENTER to start the game."
    ]

    while active:
        win.fill(BG_COLOR)
        y = HEIGHT//4
        for line in rules:
            text = FONT_SMALL.render(line, True, BLACK)
            win.blit(text, (WIDTH//2 - text.get_width()//2, y))
            y += 40

        pygame.display.update()
        clock.tick(30)

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                exit()
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_RETURN:
                    active = False

# -------------------------------
# Game Over Screen
# -------------------------------
def game_over_screen(win, player_name):
    clock = pygame.time.Clock()
    active = True

    while active:
        win.fill(BG_COLOR)
        msg1 = FONT.render("Game Over!", True, RED)
        msg2 = FONT_SMALL.render(f"{player_name} reached 30 strikes.", True, BLACK)
        msg3 = FONT_SMALL.render("Press ENTER to restart or ESC to exit.", True, BLACK)

        win.blit(msg1, (WIDTH//2 - msg1.get_width()//2, HEIGHT//3))
        win.blit(msg2, (WIDTH//2 - msg2.get_width()//2, HEIGHT//2))
        win.blit(msg3, (WIDTH//2 - msg3.get_width()//2, HEIGHT//2 + 40))

        pygame.display.update()
        clock.tick(30)

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                exit()
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_RETURN:
                    return "restart"
                elif event.key == pygame.K_ESCAPE:
                    return "exit"

# -------------------------------
# Redraw Window
# -------------------------------
def redraw_window(win, board, strikes, restart_rect, player_name):
    win.fill(BG_COLOR)

    # Board draws numbers and selection
    board.draw(win)

    # Strikes
    text = FONT_SMALL.render(f"{player_name}'s Strikes: {strikes}", True, RED)
    win.blit(text, (20, HEIGHT - 40))

    # Restart button
    pygame.draw.rect(win, BUTTON_COLOR, restart_rect)
    restart_text = FONT_SMALL.render("Restart", True, WHITE)
    win.blit(restart_text, (restart_rect.x + 10, restart_rect.y + 5))

    pygame.display.update()

# -------------------------------
# Main game loop
# -------------------------------
def main():
    pygame.init()
    win = pygame.display.set_mode((WIDTH, HEIGHT))
    pygame.display.set_caption("Sudoku")

    # Name and rules
    player_name = get_player_name(win)
    show_rules(win)

    restart_rect = pygame.Rect(WIDTH - 120, HEIGHT - 40, 100, 30)

    while True:  # Loop allows restart
        board_vals = generate_board()
        board = Board(ROWS, COLS, WIDTH, WIDTH, board_vals)
        strikes = 0
        key = None
        run = True
        clock = pygame.time.Clock()

        while run:
            clock.tick(60)
            redraw_window(win, board, strikes, restart_rect, player_name)

            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    pygame.quit()
                    exit()

                if event.type == pygame.MOUSEBUTTONDOWN:
                    pos = pygame.mouse.get_pos()
                    if restart_rect.collidepoint(pos):
                        run = False
                        break
                    clicked = board.click(pos)
                    if clicked:
                        board.select(*clicked)

                if event.type == pygame.KEYDOWN:
                    if event.key == pygame.K_1: key = 1
                    if event.key == pygame.K_2: key = 2
                    if event.key == pygame.K_3: key = 3
                    if event.key == pygame.K_4: key = 4
                    if event.key == pygame.K_5: key = 5
                    if event.key == pygame.K_6: key = 6
                    if event.key == pygame.K_7: key = 7
                    if event.key == pygame.K_8: key = 8
                    if event.key == pygame.K_9: key = 9
                    if event.key == pygame.K_DELETE or event.key == pygame.K_BACKSPACE:
                        board.clear()
                    if event.key == pygame.K_RETURN:
                        solve(board.board)

            if board.selected and key:
                if not board.place_number(key):
                    strikes += 1
                key = None

            if strikes >= 30:
                action = game_over_screen(win, player_name)
                if action == "restart":
                    run = False
                else:
                    pygame.quit()
                    exit()


if __name__ == "__main__":
    main()