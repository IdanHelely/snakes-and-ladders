from Board import Board
import random


class Player:
    def __init__(self, name, board):
        self.__check_init(name, board)
        self.name = name
        self.position = None
        self.board = board
        self.num_turns = 0
        self.player_id = random.random()

    @staticmethod
    def __check_init(name, board):
        if type(name) != str:
            raise TypeError(f"the name {name} should be of type string")
        if not name.isalpha():
            raise ValueError(f"the name {name} needs to be only alphabetic characters")
        if not isinstance(board, Board):
            raise TypeError("the provided board is not of type board")

    def __repr__(self):
        return f"Player(name={self.name}, position={self.position})"

    def __eq__(self, other):
        if not isinstance(other, Player):
            raise TypeError("to compare a player the player must be of type player")
        return other.player_id == self.player_id

    def move(self, roll):
        if type(roll) is not int:
            raise TypeError("the dice should be of type int")
        if not 0 < roll < 7:
            raise ValueError("the roll should be between 1 to 6")
        self.num_turns += 1
        for i in range(roll):
            if self.position is None:
                self.position = self.board.get_grid()
            else:
                try:
                    self.position = next(self.board)
                except StopIteration as e:
                    return True
        if self.position.leap is not None:
            self.position = self.position.leap
        if self.position.position >= len(self.board):
            return True
        return False

    def reset_player_position(self):
        self.board.reset_position()
        self.position = self.board.get_grid()
