# pyright: strict

from model import ConnectTacToeModel
from view import ConnectTacToeView
from common_types import WinConditionType, TokenPhysicsType

class ConnectTacToeController:
    _model: ConnectTacToeModel
    _view: ConnectTacToeView

    def __init__(self, model: ConnectTacToeModel, view: ConnectTacToeView):
        self._model = model
        self._view = view

    def run(self):
        i: int
        j: int

        while True:
            self._view.display_grid(self._model.grid)
            self._view.display_current_player(self._model.current_player)

            (i, j) = self._view.get_ij_one_indexed()

            if self._model.choose_cell(i, j):
                ...
            else:
                ...


def make(win_condition_type: WinConditionType, 
            token_physics_type: TokenPhysicsType) -> ConnectTacToeModel:
    ...

if __name__ == "__main__":
    model: ConnectTacToeModel = ConnectTacToeModel()
    view: ConnectTacToeView = ConnectTacToeView()

    controller: ConnectTacToeController = ConnectTacToeController(model, view)