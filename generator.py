# generator.py
import random
from solver import solve

def fill_box(board, row, col):
    nums = list(range(1, 10))
    random.shuffle(nums)
    for i in range(3):
        for j in range(3):
            board[row+i][col+j] = nums.pop()

def remove_cells(board, count):
    while count > 0:
        row = random.randint(0,8)
        col = random.randint(0,8)
        if board[row][col] != 0:
            board[row][col] = 0
            count -= 1

def generate_board():
    board = [[0 for _ in range(9)] for _ in range(9)]
    for i in range(0, 9, 3):
        fill_box(board, i, i)
    solve(board)  # Fill completely
    remove_cells(board, 40)  # Medium difficulty
    return board