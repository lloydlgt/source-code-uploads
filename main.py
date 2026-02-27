# pyright: strict

from argparse import ArgumentParser
from model import ConnectTacToeModel
from view import ConnectTacToeView
from controller import ConnectTacToeController









if __name__ == "__main__":
    model: ConnectTacToeModel = ConnectTacToeModel()
    view: ConnectTacToeView = ConnectTacToeView()


    main = ConnectTacToeController(model, view)

    main.run()












