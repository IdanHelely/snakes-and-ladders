from ADTs import MyQueue
from Board import Board
from Dice import Dice
from Player import Player


class Game:
    def __init__(self, board_width, board_height,
                 snakes_ladders={'L': {3: 9, 5: 11, 6: 24}, 'S': {20: 4, 16: 2, 18: 10}}, game_players=["Omri", "Tal"]):
        valid_board = True
        try:
            self.__board = Board(board_width, board_height, snakes_ladders)
        except (ValueError, TypeError) as e:
            print(e)
            valid_board = False
            self.__board = Board()
        self.__dice = Dice()
        self.__players = [Player(name, Board(board_width, board_height, snakes_ladders) if valid_board else Board()) for
                          name in game_players]
        self.winner = None

    def play_turn(self):
        for player in self.__players:
            roll = self.__dice.roll()
            turn = player.move(roll)
            for other_player in self.__players:
                if other_player != player:
                    print(player.position, "\no", other_player.position, "\n", player.position == other_player.position)
                if other_player != player and player.position == other_player.position:
                    print(f"{player.name} has landed on {other_player.name} and reset his position to 0")
                    other_player.reset_player_position()
            if turn:
                print(f"{player.name} reached the end and wins!")
                return player
        return None

    def run_game(self):
        print("Starting the game!")
        while True:
            winner = self.play_turn()
            if winner is not None:
                self.winner = winner
                return winner, winner.num_turns

    def solve(self):
        return self.find_the_shortest_route(goal=len(self.__board))

    def find_the_shortest_route(self, start=1, goal=None):
        queue = MyQueue([start])
        parents = {start: None}
        cells = [cell for cell in self.__board]
        # current_position = start

        while queue:
            current_position = queue.dequeue()
            current_cell = cells[current_position - 1]

            if current_position == goal:
                break

            if current_cell.next and current_cell.next.position not in parents:
                queue.enqueue(current_cell.next.position)
                parents[current_cell.next.position] = current_position

            if current_cell.leap and current_cell.leap.position not in parents:
                queue.enqueue(current_cell.leap.position)
                parents[current_cell.leap.position] = current_position

        short_path = []
        current = goal
        while current is not None:
            short_path.append(current)
            current = parents[current]

        return short_path[::-1]

    def __repr__(self):
        return f"Game(players={self.__players},\nboard={self.__board}\n****winner={self.winner if self.winner else 'game is still going on….'}****)"
