"""
Tic tab — A simple Tic Tac Toe game built with Streamlit.
"""
import streamlit as st
import streamlit.components.v1 as components

# ── Page config ──────────────────────────────────────────────────
st.set_page_config(page_title="Tic tab", page_icon="🎮", layout="centered")

# ── Theme key for localStorage ──────────────────────────────────
THEME_KEY = "tic-tab-theme"

# ── Inject theme script BEFORE any rendering ────────────────────
components.html(f"""
<script>
(function() {{
    var saved = localStorage.getItem('{THEME_KEY}');
    var prefersDark = window.matchMedia('(prefers-color-scheme: dark)').matches;
    var theme = saved || (prefersDark ? 'dark' : 'light');
    document.documentElement.setAttribute('data-theme', theme);
}})();
</script>
""", height=0)

# ── CSS ─────────────────────────────────────────────────────────
st.markdown("""
<style>
/* ─── Dark theme (default) ─── */
:root, [data-theme="dark"] {
    --bg-page: #0e1117;
    --bg-card: #1a1c23;
    --bg-cell: #1a1c23;
    --bg-cell-hover: #262730;
    --bg-winner: #1a3a2a;
    --bg-reset: #262730;
    --bg-reset-hover: #363940;
    --bg-theme-btn: #262730;
    --bg-theme-btn-hover: #363940;
    --text-primary: #fafafa;
    --text-secondary: #a0a0b0;
    --text-label: #8888a0;
    --border-card: #3a3d4a;
    --accent-x: #ff6b6b;
    --accent-o: #4ecdc4;
    --accent-draw: #f9ca24;
    --accent-win: #48c78e;
    --shadow: none;
}

/* ─── Light theme ─── */
[data-theme="light"] {
    --bg-page: #f0f2f6;
    --bg-card: #ffffff;
    --bg-cell: #ffffff;
    --bg-cell-hover: #e8ecf1;
    --bg-winner: #d4f5d4;
    --bg-reset: #ffffff;
    --bg-reset-hover: #e8ecf1;
    --bg-theme-btn: #ffffff;
    --bg-theme-btn-hover: #e8ecf1;
    --text-primary: #1a1a2e;
    --text-secondary: #555570;
    --text-label: #666680;
    --border-card: #d5d8e0;
    --accent-x: #e74c3c;
    --accent-o: #27ae60;
    --accent-draw: #f39c12;
    --accent-win: #27ae60;
    --shadow: 0 2px 12px rgba(0,0,0,0.08);
}

/* ─── Override Streamlit base ─── */
.stApp { background: var(--bg-page); }
div[data-testid="stVerticalBlockBorderWrapper"] { background: transparent !important; }
section.main > div { padding-top: 1.5rem; }

/* ─── Header ─── */
.header-wrapper {
    display: flex;
    align-items: center;
    justify-content: space-between;
    margin-bottom: 0.5rem;
}
.app-title {
    font-size: 2rem;
    font-weight: 800;
    color: var(--text-primary);
    margin: 0;
}

/* ─── Scoreboard ─── */
.scoreboard {
    display: flex;
    gap: 12px;
    justify-content: center;
    margin: 1.25rem 0;
}
.score-card {
    flex: 1;
    max-width: 110px;
    text-align: center;
    padding: 12px 6px;
    border-radius: 14px;
    background: var(--bg-card);
    border: 2px solid var(--border-card);
    box-shadow: var(--shadow);
    transition: all 0.3s;
}
.score-card.active-x { border-color: var(--accent-x); }
.score-card.active-o { border-color: var(--accent-o); }
.score-card .label {
    font-size: 0.7rem;
    text-transform: uppercase;
    letter-spacing: 1.2px;
    color: var(--text-label);
    font-weight: 700;
}
.score-card .value {
    font-size: 1.7rem;
    font-weight: 800;
    color: var(--text-primary);
}
.score-card-x .value { color: var(--accent-x); }
.score-card-o .value { color: var(--accent-o); }
.score-card-draw .value { color: var(--accent-draw); }

/* ─── Status ─── */
.status-text {
    text-align: center;
    font-size: 1.1rem;
    font-weight: 600;
    color: var(--text-primary);
    margin-bottom: 0.75rem;
    min-height: 26px;
}

/* ─── Board (CSS grid for visual, buttons below) ─── */
.board-grid {
    display: grid;
    grid-template-columns: repeat(3, 1fr);
    grid-template-rows: repeat(3, 1fr);
    gap: 10px;
    max-width: 330px;
    margin: 0 auto 1.5rem;
    aspect-ratio: 1;
}

/* ─── Cell buttons override ─── */
div[data-testid="stButton"] button {
    width: 100% !important;
    height: 100px !important;
    font-size: 2.4rem !important;
    font-weight: 800 !important;
    border-radius: 14px !important;
    border: 2px solid var(--border-card) !important;
    background: var(--bg-cell) !important;
    color: var(--text-primary) !important;
    box-shadow: var(--shadow) !important;
    transition: all 0.15s !important;
    padding: 0 !important;
    display: flex !important;
    align-items: center !important;
    justify-content: center !important;
}
div[data-testid="stButton"] button:hover {
    background: var(--bg-cell-hover) !important;
    transform: scale(1.03);
}
div[data-testid="stButton"] button:disabled {
    cursor: default;
    opacity: 1;
}

/* Cell with X */
.x-cell button { color: var(--accent-x) !important; }
/* Cell with O */
.o-cell button { color: var(--accent-o) !important; }
/* Winner cell */
.win-cell button {
    background: var(--bg-winner) !important;
    animation: pulse 0.8s infinite alternate;
}
@keyframes pulse {
    from { transform: scale(1); }
    to { transform: scale(1.06); }
}

/* ─── Reset button ─── */
div[data-testid="stButton"] button.reset-btn-style {
    background: var(--bg-reset) !important;
    height: 48px !important;
    font-size: 1rem !important;
    font-weight: 600 !important;
    border-radius: 12px !important;
    max-width: 220px !important;
    margin: 0 auto !important;
    display: block !important;
}
div[data-testid="stButton"] button.reset-btn-style:hover {
    background: var(--bg-reset-hover) !important;
}

/* ─── Theme toggle ─── */
div[data-testid="stButton"] button.theme-btn-style {
    background: var(--bg-theme-btn) !important;
    height: 40px !important;
    font-size: 0.9rem !important;
    font-weight: 600 !important;
    border-radius: 10px !important;
    width: auto !important;
}
div[data-testid="stButton"] button.theme-btn-style:hover {
    background: var(--bg-theme-btn-hover) !important;
}

/* ─── Footer ─── */
.footer {
    text-align: center;
    color: var(--text-secondary);
    font-size: 0.8rem;
    margin-top: 2rem;
}
</style>
""", unsafe_allow_html=True)

# ── Session state ───────────────────────────────────────────────
DEFAULTS = {
    "board": [""] * 9,
    "current_player": "X",
    "winner": None,
    "winning_cells": [],
    "game_over": False,
    "score_x": 0,
    "score_o": 0,
    "score_draw": 0,
}
for key, val in DEFAULTS.items():
    if key not in st.session_state:
        st.session_state[key] = val

# ── Game logic ──────────────────────────────────────────────────
WIN_COMBOS = [
    [0, 1, 2], [3, 4, 5], [6, 7, 8],
    [0, 3, 6], [1, 4, 7], [2, 5, 8],
    [0, 4, 8], [2, 4, 6],
]


def check_winner(board):
    for combo in WIN_COMBOS:
        a, b, c = combo
        if board[a] and board[a] == board[b] == board[c]:
            return board[a], combo
    if all(board):
        return "draw", []
    return None, []


def ai_move(board):
    """Simple AI: first available cell."""
    for i in range(9):
        if board[i] == "":
            return i
    return None


def handle_cell_click(idx):
    if st.session_state.game_over:
        return
    if st.session_state.board[idx] != "":
        return

    # Player X moves
    st.session_state.board[idx] = "X"
    w, wc = check_winner(st.session_state.board)

    if w:
        st.session_state.winner = w
        st.session_state.winning_cells = wc if w != "draw" else []
        st.session_state.game_over = True
        if w == "X":
            st.session_state.score_x += 1
        elif w == "draw":
            st.session_state.score_draw += 1
        return

    # AI O moves
    st.session_state.current_player = "O"
    ai_idx = ai_move(st.session_state.board)
    if ai_idx is not None:
        st.session_state.board[ai_idx] = "O"

    w, wc = check_winner(st.session_state.board)
    if w:
        st.session_state.winner = w
        st.session_state.winning_cells = wc if w != "draw" else []
        st.session_state.game_over = True
        if w == "O":
            st.session_state.score_o += 1
        elif w == "draw":
            st.session_state.score_draw += 1
        return

    st.session_state.current_player = "X"


def reset_game():
    st.session_state.board = [""] * 9
    st.session_state.current_player = "X"
    st.session_state.winner = None
    st.session_state.winning_cells = []
    st.session_state.game_over = False


# ── Header with theme toggle ────────────────────────────────────
col_h1, col_h2 = st.columns([3, 1])
with col_h1:
    st.markdown('<h1 class="app-title">🎮 Tic tab</h1>', unsafe_allow_html=True)
with col_h2:
    # Read query param for current theme
    qp_theme = st.query_params.get("theme", "dark")
    is_dark = qp_theme != "light"
    theme_label = "🌙 Dark" if is_dark else "☀️ Light"
    if st.button(theme_label, key="theme_toggle", use_container_width=True):
        new_theme = "light" if is_dark else "dark"
        st.query_params["theme"] = new_theme
        components.html(f"""
        <script>
            document.documentElement.setAttribute('data-theme', '{new_theme}');
            localStorage.setItem('{THEME_KEY}', '{new_theme}');
            window.location.reload();
        </script>
        """, height=0)
        st.stop()

# ── Scoreboard ──────────────────────────────────────────────────
active_x = st.session_state.current_player == "X" and not st.session_state.game_over
active_o = st.session_state.current_player == "O" and not st.session_state.game_over

st.markdown(f"""
<div class="scoreboard">
    <div class="score-card score-card-x {'active-x' if active_x else ''}">
        <div class="label">X (You)</div>
        <div class="value">{st.session_state.score_x}</div>
    </div>
    <div class="score-card score-card-draw">
        <div class="label">Draws</div>
        <div class="value">{st.session_state.score_draw}</div>
    </div>
    <div class="score-card score-card-o {'active-o' if active_o else ''}">
        <div class="label">O (AI)</div>
        <div class="value">{st.session_state.score_o}</div>
    </div>
</div>
""", unsafe_allow_html=True)

# ── Status message ──────────────────────────────────────────────
if st.session_state.winner == "draw":
    status = "🤝 It's a draw!"
elif st.session_state.winner == "X":
    status = "🎉 You won!"
elif st.session_state.winner == "O":
    status = "🤖 AI won!"
else:
    status = "Your turn &mdash; you are **X**"
st.markdown(f'<div class="status-text">{status}</div>', unsafe_allow_html=True)

# ── Game board ──────────────────────────────────────────────────
for row in range(3):
    cols = st.columns(3)
    for col in range(3):
        idx = row * 3 + col
        val = st.session_state.board[idx]
        is_win = idx in st.session_state.winning_cells
        disabled = st.session_state.game_over or val != ""

        # Determine the display label
        if val:
            label = val
        else:
            label = " "  # single space for empty cells

        with cols[col]:
            # Wrap in a container for CSS targeting
            css_class = ""
            if val == "X":
                css_class = "x-cell"
            elif val == "O":
                css_class = "o-cell"
            if is_win:
                css_class += " win-cell" if css_class else "win-cell"

            if css_class:
                st.markdown(f'<div class="{css_class}">', unsafe_allow_html=True)
            if st.button(label, key=f"c_{idx}", disabled=disabled, use_container_width=True):
                handle_cell_click(idx)
                st.rerun()
            if css_class:
                st.markdown('</div>', unsafe_allow_html=True)

# ── Reset button ────────────────────────────────────────────────
st.markdown("<br>", unsafe_allow_html=True)
c1, c2, c3 = st.columns([1, 2, 1])
with c2:
    if st.button("🔄 New Game", key="reset", use_container_width=True):
        reset_game()
        st.rerun()

# ── Footer ──────────────────────────────────────────────────────
st.markdown('<div class="footer">Tic tab &mdash; Tic Tac Toe</div>', unsafe_allow_html=True)
