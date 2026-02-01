import streamlit as st

from judge import judge_with_rules
from state import GameState

# ---------- Page Config ----------
st.set_page_config(
    page_title="AI Judge – RPS Plus",
    page_icon="🎮",
    layout="centered"
)

# ---------- Custom CSS ----------
st.markdown("""
<style>
body {
    background-color: #0f172a;
}
.main-title {
    font-size: 42px;
    font-weight: 800;
    text-align: center;
    color: #38bdf8;
}
.subtitle {
    text-align: center;
    font-size: 16px;
    color: #cbd5e1;
    margin-bottom: 30px;
}
.card {
    background: #020617;
    padding: 25px;
    border-radius: 16px;
    border: 1px solid #1e293b;
    margin-top: 20px;
}
.badge-valid {
    color: #22c55e;
    font-weight: bold;
}
.badge-invalid {
    color: #ef4444;
    font-weight: bold;
}
.badge-unclear {
    color: #facc15;
    font-weight: bold;
}
.label {
    color: #94a3b8;
    font-size: 14px;
}
.value {
    color: #e5e7eb;
    font-size: 18px;
    font-weight: 600;
}
</style>
""", unsafe_allow_html=True)

# ---------- Title ----------
st.markdown("<div class='main-title'>🎮 AI Judge</div>", unsafe_allow_html=True)
st.markdown("<div class='subtitle'>Rock · Paper · Scissors · Bomb</div>", unsafe_allow_html=True)

# ---------- Session State ----------
if "game_state" not in st.session_state:
    st.session_state.game_state = GameState()

state = st.session_state.game_state

# ---------- Input ----------
user_input = st.text_input(
    "Enter your move (free text)",
    placeholder="e.g. rock, bomb, big strong thing..."
)

col1, col2 = st.columns(2)

# ---------- Judge Button ----------
with col1:
    judge_clicked = st.button("⚖️ Judge Move", use_container_width=True)

# ---------- Reset Button ----------
with col2:
    reset_clicked = st.button("🔄 Reset Game", use_container_width=True)

# ---------- Reset Logic ----------
if reset_clicked:
    st.session_state.game_state = GameState()
    st.success("Game reset successfully!")

# ---------- Judging Logic ----------
if judge_clicked:
    if not user_input.strip():
        st.warning("Please enter a move.")
    else:
        result = judge_with_rules(user_input, state)

        if result["user_move_interpreted"] == "bomb" and result["status"] == "VALID":
            state.user_bomb_used = True

        # ---------- Result Card ----------
        st.markdown("<div class='card'>", unsafe_allow_html=True)

        st.markdown(f"<div class='label'>Round</div><div class='value'>{result['round']}</div>", unsafe_allow_html=True)
        st.markdown("<br>", unsafe_allow_html=True)

        st.markdown(
            f"<div class='label'>Interpreted Move</div>"
            f"<div class='value'>{result['user_move_interpreted']}</div>",
            unsafe_allow_html=True
        )
        st.markdown("<br>", unsafe_allow_html=True)

        status_class = {
            "VALID": "badge-valid",
            "INVALID": "badge-invalid",
            "UNCLEAR": "badge-unclear"
        }[result["status"]]

        st.markdown(
            f"<div class='label'>Status</div>"
            f"<div class='{status_class}'>{result['status']}</div>",
            unsafe_allow_html=True
        )
        st.markdown("<br>", unsafe_allow_html=True)

        st.markdown(
            f"<div class='label'>Explanation</div>"
            f"<div class='value'>{result['reason']}</div>",
            unsafe_allow_html=True
        )
        st.markdown("<br>", unsafe_allow_html=True)

        st.markdown(
            f"<div class='label'>Round Result</div>"
            f"<div class='value'>{result['round_result']}</div>",
            unsafe_allow_html=True
        )

        st.markdown("</div>", unsafe_allow_html=True)

        state.next_round()
