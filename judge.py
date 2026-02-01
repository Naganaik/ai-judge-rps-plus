VALID_MOVES = ["rock", "paper", "scissors", "bomb"]

def judge_with_rules(user_input, state):
    text = user_input.lower().strip()

    interpreted_move = None
    for move in VALID_MOVES:
        if move in text:
            interpreted_move = move
            break

    # UNCLEAR input
    if interpreted_move is None:
        return {
            "round": state.round,
            "user_move_interpreted": None,
            "status": "UNCLEAR",
            "reason": "The input does not clearly map to any valid move.",
            "round_result": "NO_RESULT"
        }

    # Bomb reused
    if interpreted_move == "bomb" and state.user_bomb_used:
        return {
            "round": state.round,
            "user_move_interpreted": "bomb",
            "status": "INVALID",
            "reason": "Bomb can only be used once.",
            "round_result": "NO_RESULT"
        }

    # Valid move
    return {
        "round": state.round,
        "user_move_interpreted": interpreted_move,
        "status": "VALID",
        "reason": f"{interpreted_move.capitalize()} is a valid move according to the rules.",
        "round_result": "DRAW"
    }
