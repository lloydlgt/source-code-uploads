# pyright: strict

from common_types import Player, WinConditionType, TokenPhysicsType
from collections.abc import Sequence

class ConnectTacToeModel:
    def __init__(self) -> None:
        self._player = Player.P1
        self._grid: list[list[str]] = [['.' for _ in range(self.col_count)] for _ in range(self.row_count)]

    @property
    def current_player(self) -> Player:
        return self._player
    
    @property
    def winner(self) -> Player | None:
        for i in range(self.row_count - 2):
            for j in range(self.col_count - 2):
                if self._grid[i][j] == self._grid[i][j + 1] == self._grid[i][j + 2]:
                    if self._grid[i][j] == 'A':
                        return Player.P1
                    else:
                        return Player.P2
                
                if self._grid[i][j] == self._grid[i + 1][j] == self._grid[i + 2][j]:
                    if self._grid[i][j] == 'A':
                        return Player.P1
                    else:
                        return Player.P2
                    
        return None
        # for i in range(self.row_count):
        #     curr_row = set(self._grid[i])
        #     if len(curr_row) == 1:
        #         if 'A' in curr_row:
        #             return Player.P1
        #         else:
        #             return Player.P2
        
        # for j in range(self.col_count):
        #     curr_col: list[str] = []
        #     for i in range(self.row_count):
        #         curr_col.append(self._grid[i][j])
        #     if len(curr_col) == 1:
        #         if 'A' in curr_col:
        #             return Player.P1
        #         else:
        #             return Player.P2

    @property
    def is_game_done(self) -> bool:
        # Tic-Tac-Toe Win Condition
        # for i in range(self.row_count):
        #     if len(set(self._grid[i])) == 1:
        #         return True
        
        # for j in range(self.col_count):
        #     curr_col: list[str] = []
        #     for i in range(self.row_count):
        #         curr_col.append(self._grid[i][j])
        #     if len(set(curr_col)) == 1:
        #         return True
        
        # Tic-Tac-Toe Win Condition Checkpoint
        for i in range(self.row_count - 2):
            for j in range(self.col_count - 2):
                if self._grid[i][j] == '.':
                    continue

                if self._grid[i][j] == self._grid[i][j + 1] == self._grid[i][j + 2]:
                    return True
                
                if self._grid[i][j] == self._grid[i + 1][j] == self._grid[i + 2][j]:
                    return True
                
        # Full grid
        for i in range(self.row_count):
            if '.' in self._grid[i]:
                return False
            
        return False

        # return true or false whether game is finished or not
        # handles ties
        # conditions:
        # 1. winner
        # 2. full grid
        # 3. ties

    def choose_cell(self, row: int, col: int) -> bool:
        if self._grid[row][col] == '.':
            if self.current_player is Player.P1:
                self._grid[row][col] = 'A'
                self._player = Player.P2
            else:
                self._grid[row][col] = 'B'
                self._player = Player.P1
            return True
        
        return False

    @property
    def row_count(self) -> int:
        return 6
    
    @property
    def col_count(self) -> int:
        return 7
    
    def get_owner(self, row: int, col: int) -> Player | None:
        curr_cell = self._grid[row][col]

        if curr_cell == 'A':
            return Player.P1
        if curr_cell == 'B':
            return Player.P2
        
        return None
    
    @property
    def grid(self) -> Sequence[list[str]]:
        return tuple(list(''.join(row)) for row in self._grid)



