# pyright: strict

from common_types import Player

class ConnectTacToeView:
    def display_grid(self, grid: list[list[str]]) -> str:
        new_grid = ["".join(row) for row in grid]
        return "\n".join(new_grid)

    def display_current_player(self, player: Player):
        if player == Player.P1:
            return "Player 1"
        else:
            return "Player 2"

    def get_ij_one_indexed(self) -> tuple[int, int]:
        i: int = -1
        j: int = -1

        while not(1 <= i <= 7 and 1 <= j <= 6):
            i = int(input("Input an x coordinate here [1 indexed] "))
            j = int(input("Input a y coordinate here [1 indexed] "))

        return i - 1, j - 1 # Transform to 0-indexed

    def display_winner(self, winner: Player | None) -> str:
        if winner:
            if winner == Player.P1:
                return "Player 1 Wins!"
            else:
                return "Player 2 Wins!"
            
        return "No one Wins!"
    
    def display_invalid_shot(self):
        return "Invalid Shot"