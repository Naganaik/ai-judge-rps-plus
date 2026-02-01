import json

from judge import judge_with_rules
from state import GameState

state = GameState()

while True:
    user_input = input("Enter your move (type quit to stop): ")

    if user_input.lower() == "quit":
        break

    result = judge_with_rules(user_input, state)

    if result["user_move_interpreted"] == "bomb" and result["status"] == "VALID":
        state.user_bomb_used = True

    print(json.dumps(result, indent=2))
    state.next_round()
