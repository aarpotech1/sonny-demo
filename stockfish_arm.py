#!/usr/bin/env python3
"""STOCKFISH ARM — Sonny's chess eyes, by AARPOTECH.
Stockfish 17.1 (free, open source, GPL) lives aboard as her
chess engine — the strongest chess mind on Earth, riding as an
instrument. The arrangement is the family arrangement:

HER LAW ON TOP, ITS EYES UNDERNEATH. The arm proposes; her
kept board disposes. Every move the engine suggests is
verified legal on her own board (python-chess) before it
counts as hers, and the score is kept by her record, never by
the engine. The engine thinks; it does not testify.

Where the engine binary is not aboard (the demo carries this
module as a door), the arm reports STANDBY and names the door:
the official Stockfish release, fetched when the Captain says."""
import os, subprocess, sys

HERE = os.path.dirname(os.path.abspath(__file__))
ENGINE = os.path.join(HERE, "programs", "stockfish", "stockfish", "stockfish-ubuntu-x86-64")

def aboard():
    return os.path.isfile(ENGINE) and os.access(ENGINE, os.X_OK)

def best_move(fen, depth=15):
    """Ask the engine for its best move in UCI; None if ashore."""
    if not aboard():
        return None
    p = subprocess.run(
        [ENGINE],
        input=f"uci\nisready\nposition fen {fen}\ngo depth {depth}\nquit\n",
        capture_output=True, text=True, timeout=120)
    for ln in p.stdout.splitlines():
        if ln.startswith("bestmove"):
            return ln.split()[1]
    return None

def her_move(board, depth=15):
    """The full ceremony: engine proposes, her board verifies.
    Returns (san, source) — source names where the move came from."""
    uci = best_move(board.fen(), depth)
    if uci is None:
        return None, "STANDBY — the engine is ashore in this build"
    import chess
    mv = chess.Move.from_uci(uci)
    if mv not in board.legal_moves:
        return None, f"REFUSED — the engine proposed {uci}, her board calls it illegal; nothing sent"
    return board.san(mv), "Stockfish 17.1, verified legal on her kept board"

if __name__ == "__main__":
    import chess
    b = chess.Board(sys.argv[1]) if len(sys.argv) > 1 else chess.Board()
    print("engine aboard:", aboard())
    print(her_move(b))
