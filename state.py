class GameState:
    def __init__(self):
        self.round = 1
        self.user_bomb_used = False

    def next_round(self):
        self.round += 1
