# board.py
import pygame
from constants import *
from solver import valid, solve

class Board:
    def __init__(self, rows, cols, width, height, board):
        self.rows = rows
        self.cols = cols
        self.width = width
        self.height = height
        self.board = board
        self.selected = None

    def draw(self, win):
        gap = self.width / 9

        # Draw numbers
        for i in range(self.rows):
            for j in range(self.cols):
                num = self.board[i][j]
                if num != 0:
                    text = FONT.render(str(num), True, BLACK)
                    win.blit(text, (j*gap + (gap/2 - text.get_width()/2),
                                    i*gap + (gap/2 - text.get_height()/2)))

        # Draw grid lines
        for i in range(self.rows+1):
            thickness = 4 if i % 3 == 0 else 1
            pygame.draw.line(win, GRID_COLOR, (0, i*gap), (self.width, i*gap), thickness)
            pygame.draw.line(win, GRID_COLOR, (i*gap,0), (i*gap,self.height), thickness)

        # Draw selected cell border
        if self.selected:
            row, col = self.selected
            pygame.draw.rect(win, BLUE, (col*gap, row*gap, gap, gap), 3)

    def select(self, row, col):
        self.selected = (row, col)

    def clear(self):
        if self.selected:
            row, col = self.selected
            if self.board[row][col] != 0:
                self.board[row][col] = 0

    def place_number(self, num):
        if self.selected:
            row, col = self.selected
            if self.board[row][col] == 0:
                if valid(self.board, num, (row,col)):
                    self.board[row][col] = num
                    return True
                else:
                    return False

    def click(self, pos):
        if pos[0] < self.width and pos[1] < self.height:
            gap = self.width / 9
            x = int(pos[0] // gap)
            y = int(pos[1] // gap)
            return (y, x)
        return None