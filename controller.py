# pyright: strict

from model import ConnectTacToeModel
from view import ConnectTacToeView
from common_types import WinConditionType, TokenPhysicsType
import os
from time import sleep

def clear():
    os.system('cls' if os.name == 'nt' else 'clear')

class ConnectTacToeController:
    _model: ConnectTacToeModel
    _view: ConnectTacToeView

    def __init__(self, model: ConnectTacToeModel, view: ConnectTacToeView):
        self._model = model
        self._view = view

    def run(self):
        while not self._model.is_game_done:
            clear()
            self._view.display_grid(self._model.grid)
            self._view.display_current_player(self._model.current_player)

            i, j = self._view.get_ij_one_indexed()

            success = self._model.choose_cell(i, j)
            if success:
                ...
            else:
                clear()
                self._view.display_grid(self._model.grid)
                self._view.display_invalid_shot()
                sleep(0.76)
        
        clear()
        self._view.display_grid(self._model.grid)
        self._view.display_winner(self._model.winner)
