# pyright: strict

from common_types import Player
from collections.abc import Sequence

class ConnectTacToeView:
    def display_grid(self, grid: Sequence[list[str]]) -> None:
        new_grid = ["".join(row) for row in grid]
        print("\n".join(new_grid))

    def display_current_player(self, player: Player) -> None:
        if player is Player.P1:
            print("Player 1")
        else:
            print("Player 2")

    def get_ij_one_indexed(self) -> tuple[int, int]:
        i: int = -1
        j: int = -1

        while not(1 <= i <= 6 and 1 <= j <= 7):
            i = int(input("Input an i coordinate here [1 indexed] "))
            j = int(input("Input a j coordinate here [1 indexed] "))

        return i - 1, j - 1 # Transform to 0-indexed

    def display_winner(self, winner: Player | None) -> None:
        if winner:
            if winner == Player.P1:
                print("Player 1 Wins!")
            else:
                print("Player 2 Wins!")
            
    
    def display_invalid_shot(self) -> None:
        print("Invalid Shot")