import random
import os
import time

def clear_screen():
    """Clears the console screen."""
    os.system('cls' if os.name == 'nt' else 'clear')

def create_board(size=4):
    """Creates a shuffled board of paired symbols."""
    symbols = ['🍎', '🍊', '🍋', '🍉', '🍇', '🍓', '🍒', '🍍']
    pairs = symbols[:(size * size) // 2] * 2
    random.shuffle(pairs)
    board = [pairs[i:i + size] for i in range(0, len(pairs), size)]
    return board

def display_board(board, revealed):
    """Displays the current state of the board."""
    clear_screen()
    print("  " + " ".join([str(i) for i in range(len(board))]))
    print("  " + "--" * len(board))
    for r_idx, row in enumerate(board):
        display_row = f"{r_idx}|"
        for c_idx, symbol in enumerate(row):
            if revealed[r_idx][c_idx]:
                display_row += f" {symbol}"
            else:
                display_row += " ?"
        print(display_row)

def get_player_move(prompt):
    """Gets a valid row and column from the player."""
    while True:
        try:
            move = input(f"{prompt} (row, col): ")
            r, c = map(int, move.split(','))
            return r, c
        except ValueError:
            print("Invalid format. Please use 'row,col' (e.g., 0,2).")
        except IndexError:
            print("Invalid coordinates. Please enter valid row and column.")

def play_game():
    """Main game loop."""
    board_size = 4
    board = create_board(board_size)
    revealed = [[False for _ in range(board_size)] for _ in range(board_size)]
    matched_pairs = 0

    print("Welcome to Memory Game!")
    time.sleep(2)

    while matched_pairs < (board_size * board_size) // 2:
        display_board(board, revealed)
        
        # Get first card selection
        r1, c1 = get_player_move("Select the first card")
        if not (0 <= r1 < board_size and 0 <= c1 < board_size and not revealed[r1][c1]):
            print("Invalid selection. Try again.")
            time.sleep(1)
            continue
        revealed[r1][c1] = True
        display_board(board, revealed)

        # Get second card selection
        r2, c2 = get_player_move("Select the second card")
        if not (0 <= r2 < board_size and 0 <= c2 < board_size and not revealed[r2][c2]):
            print("Invalid selection. Try again.")
            revealed[r1][c1] = False # Un-reveal first card
            time.sleep(1)
            continue
        revealed[r2][c2] = True
        display_board(board, revealed)
        
        # Check for a match
        if board[r1][c1] == board[r2][c2]:
            print("You found a match! 🎉")
            matched_pairs += 1
            time.sleep(1)
        else:
            print("No match. Try again. 🤔")
            time.sleep(1.5)
            revealed[r1][c1] = False
            revealed[r2][c2] = False
    
    # Game over
    clear_screen()
    print("Congratulations! You've found all the pairs! 🎉🎉🎉")

if __name__ == "__main__":
    play_game()

