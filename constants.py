# constants.py

# Window
WIDTH, HEIGHT = 540, 600
ROWS, COLS = 9, 9
SQUARE_SIZE = WIDTH // COLS

# Colors (RGB)
WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
GREY = (128, 128, 128)
BLUE = (50, 50, 255)
RED = (255, 0, 0)
GREEN = (0, 200, 0)
BG_COLOR = (245, 245, 220)        # Beige background
GRID_COLOR = (50, 50, 50)         # Dark grid
HIGHLIGHT_COLOR = (173, 216, 230) # Light blue for selection
BUTTON_COLOR = (100, 200, 100)
BUTTON_HOVER = (50, 150, 50)

# Fonts
import pygame
pygame.font.init()
FONT = pygame.font.SysFont("comicsans", 40)
FONT_SMALL = pygame.font.SysFont("comicsans", 20)