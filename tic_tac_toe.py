import os

class TicTacToe:
    def __init__(self):
        self.board = [' ' for _ in range(9)]  # 3x3 board represented as a list
        self.current_player = 'X'
        self.winner = None
        self.game_over = False
        
    def display_board(self):
        """Display the current board state"""
        os.system('cls' if os.name == 'nt' else 'clear')  # Clear screen
        print("\n")
        print(f" {self.board[0]} | {self.board[1]} | {self.board[2]} ")
        print("---+---+---")
        print(f" {self.board[3]} | {self.board[4]} | {self.board[5]} ")
        print("---+---+---")
        print(f" {self.board[6]} | {self.board[7]} | {self.board[8]} ")
        print("\n")
    
    def display_instructions(self):
        """Show the position numbers for reference"""
        print("Position guide:")
        print(" 1 | 2 | 3 ")
        print("---+---+---")
        print(" 4 | 5 | 6 ")
        print("---+---+---")
        print(" 7 | 8 | 9 ")
        print("\n")
    
    def make_move(self, position):
        """Place the current player's mark at the specified position"""
        if self.board[position] == ' ':
            self.board[position] = self.current_player
            return True
        return False
    
    def check_winner(self):
        """Check if there's a winner"""
        # Winning combinations (rows, columns, diagonals)
        winning_combinations = [
            [0, 1, 2], [3, 4, 5], [6, 7, 8],  # Rows
            [0, 3, 6], [1, 4, 7], [2, 5, 8],  # Columns
            [0, 4, 8], [2, 4, 6]               # Diagonals
        ]
        
        for combo in winning_combinations:
            if self.board[combo[0]] == self.board[combo[1]] == self.board[combo[2]] != ' ':
                self.winner = self.board[combo[0]]
                self.game_over = True
                return True
        
        # Check for tie
        if ' ' not in self.board:
            self.game_over = True
            
        return False
    
    def switch_player(self):
        """Switch to the other player"""
        self.current_player = 'O' if self.current_player == 'X' else 'X'
    
    def get_valid_moves(self):
        """Return list of available positions"""
        return [i for i, spot in enumerate(self.board) if spot == ' ']
    
    def play(self):
        """Main game loop"""
        print("Welcome to Tic-Tac-Toe!")
        print("Player X goes first.")
        self.display_instructions()
        input("Press Enter to start...")
        
        while not self.game_over:
            self.display_board()
            
            # Get player move
            valid_moves = self.get_valid_moves()
            
            try:
                move = input(f"Player {self.current_player}, choose a position (1-9): ")
                position = int(move) - 1  # Convert to 0-based index
                
                if position not in range(9):
                    print("Invalid position! Please choose a number between 1 and 9.")
                    input("Press Enter to continue...")
                    continue
                    
                if not self.make_move(position):
                    print("That position is already taken! Choose another.")
                    input("Press Enter to continue...")
                    continue
                    
            except ValueError:
                print("Invalid input! Please enter a number.")
                input("Press Enter to continue...")
                continue
            
            # Check game state
            if self.check_winner():
                self.display_board()
                if self.winner:
                    print(f"🎉 Player {self.winner} wins! 🎉")
                else:
                    print("It's a tie!")
            
            self.switch_player()
        
        # Ask for rematch
        if input("\nPlay again? (y/n): ").lower() == 'y':
            self.__init__()  # Reset the game
            self.play()
        else:
            print("Thanks for playing!")

# Advanced version with AI opponent
class TicTacToeAI(TicTacToe):
    def __init__(self, vs_computer=True):
        super().__init__()
        self.vs_computer = vs_computer
        self.human_player = 'X'
        self.computer_player = 'O'
    
    def minimax(self, board, depth, is_maximizing):
        """
        Minimax algorithm for AI moves
        Returns best score for current board state
        """
        # Check terminal states
        if self.check_winner_state(board):
            if self.winner == self.computer_player:
                return 1
            elif self.winner == self.human_player:
                return -1
            else:
                return 0
        
        if is_maximizing:
            best_score = -float('inf')
            for i in range(9):
                if board[i] == ' ':
                    board[i] = self.computer_player
                    score = self.minimax(board, depth + 1, False)
                    board[i] = ' '
                    best_score = max(score, best_score)
            return best_score
        else:
            best_score = float('inf')
            for i in range(9):
                if board[i] == ' ':
                    board[i] = self.human_player
                    score = self.minimax(board, depth + 1, True)
                    board[i] = ' '
                    best_score = min(score, best_score)
            return best_score
    
    def check_winner_state(self, board):
        """Check winner for minimax algorithm"""
        winning_combinations = [
            [0, 1, 2], [3, 4, 5], [6, 7, 8],
            [0, 3, 6], [1, 4, 7], [2, 5, 8],
            [0, 4, 8], [2, 4, 6]
        ]
        
        for combo in winning_combinations:
            if board[combo[0]] == board[combo[1]] == board[combo[2]] != ' ':
                self.winner = board[combo[0]]
                return True
        
        if ' ' not in board:
            self.winner = None
            return True
            
        return False
    
    def get_computer_move(self):
        """Get the best move for computer using minimax"""
        best_score = -float('inf')
        best_move = None
        
        for i in range(9):
            if self.board[i] == ' ':
                self.board[i] = self.computer_player
                score = self.minimax(self.board, 0, False)
                self.board[i] = ' '
                
                if score > best_score:
                    best_score = score
                    best_move = i
        
        return best_move
    
    def play(self):
        """Main game loop with AI option"""
        print("\nWelcome to Tic-Tac-Toe!")
        
        if self.vs_computer:
            print("Playing against Computer AI")
            choice = input("Choose your symbol (X goes first, O goes second): ").upper()
            if choice in ['X', 'O']:
                self.human_player = choice
                self.computer_player = 'O' if choice == 'X' else 'X'
            print(f"You are {self.human_player}, Computer is {self.computer_player}")
        else:
            print("Two-player mode")
        
        self.display_instructions()
        input("Press Enter to start...")
        
        while not self.game_over:
            self.display_board()
            
            if self.vs_computer and self.current_player == self.computer_player:
                print("Computer is thinking...")
                import time
                time.sleep(1)  # Add a small delay for effect
                
                move = self.get_computer_move()
                if move is not None:
                    self.make_move(move)
                    print(f"Computer chose position {move + 1}")
                    time.sleep(1)
            else:
                # Human player's turn
                valid_moves = self.get_valid_moves()
                
                try:
                    move = input(f"Player {self.current_player}, choose a position (1-9): ")
                    position = int(move) - 1
                    
                    if position not in range(9):
                        print("Invalid position! Please choose a number between 1 and 9.")
                        input("Press Enter to continue...")
                        continue
                        
                    if not self.make_move(position):
                        print("That position is already taken! Choose another.")
                        input("Press Enter to continue...")
                        continue
                        
                except ValueError:
                    print("Invalid input! Please enter a number.")
                    input("Press Enter to continue...")
                    continue
            
            # Check game state
            if self.check_winner():
                self.display_board()
                if self.winner:
                    if self.vs_computer and self.winner == self.computer_player:
                        print("💻 Computer wins! 💻")
                    elif self.vs_computer and self.winner == self.human_player:
                        print("🎉 You win! 🎉")
                    else:
                        print(f"🎉 Player {self.winner} wins! 🎉")
                else:
                    print("It's a tie!")
                self.game_over = True
            
            self.switch_player()
        
        # Ask for rematch
        if input("\nPlay again? (y/n): ").lower() == 'y':
            self.__init__(self.vs_computer)  # Reset the game
            self.play()
        else:
            print("Thanks for playing!")

# Main execution
if __name__ == "__main__":
    print("Tic-Tac-Toe Game")
    print("1. Two Players")
    print("2. Play against Computer AI")
    
    choice = input("Choose game mode (1 or 2): ")
    
    if choice == '2':
        game = TicTacToeAI(vs_computer=True)
    else:
        game = TicTacToe()
    
    game.play()