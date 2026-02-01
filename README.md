## AI Judge – Rock Paper Scissors Plus

This project implements a prompt-driven AI Judge for a simplified Rock-Paper-Scissors Plus game.  
The system evaluates user moves provided as free-text input and returns structured, explainable decisions.

---

## Objective

The objective of this assignment is to design an AI-based judge that:
- Interprets user intent from free-text input
- Validates moves against predefined rules
- Handles ambiguous and invalid inputs
- Provides clear explanations for each decision

The focus is on **prompt design, instruction clarity, edge-case handling, and explainability**, rather than building a full game engine.

---

## Game Rules

- Valid moves: `rock`, `paper`, `scissors`, `bomb`
- `bomb` can be used only once
- `bomb` beats all other moves
- `bomb` vs `bomb` results in a draw
- Ambiguous inputs are marked as `UNCLEAR`
- Invalid or unclear moves waste the turn

---

## Project Structure

ai_judge/
├── main.py
├── judge.py
├── prompt.py
├── state.py
└── README.md


---

## Architecture Overview

The solution is designed with clear separation of concerns:

- **Intent Understanding**  
  Interprets the user's intended move from free-text input.

- **Game Logic**  
  Applies the game rules and validates moves.

- **Response Generation**  
  Produces structured, explainable output for each round.

Minimal state is maintained (round number and bomb usage), as permitted by the assignment constraints.

---

## Design Decisions

- Prompt-driven decision logic
- Simple and explainable rule validation
- Minimal state management
- Avoidance of over-engineering
- Focus on clarity over complexity

---

## Edge Cases Handled

- Ambiguous or unclear user input
- Invalid or non-existent moves
- Reuse of the `bomb` move
- Turn wastage for invalid or unclear actions

---

## LLM Integration Note

**The judge logic is modular and can be replaced with a live LLM (e.g., Gemini) by swapping the decision layer. Due to API availability constraints on the free tier, the submission uses a local judge implementation.**

This ensures reliable execution while preserving an LLM-ready architecture.

---

## How to Run

From the project directory:

```bash
python main.py

Example inputs:

rock
bomb
bomb
big strong thing
laser
