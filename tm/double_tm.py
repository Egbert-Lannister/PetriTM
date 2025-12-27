from tm.turing_machine import TuringMachine


def double_delta(state, symbol):
    # q0: scan for unmarked 1
    if state == "q0":
        if symbol == "1":
            return "q1", "X", "R"
        if symbol == "X":
            return "q0", "X", "R"
        if symbol == "_":
            return "q_accept", "_", "N"  # accept when no 1 left

    # q1: go to end
    if state == "q1":
        if symbol in ("1", "X"):
            return "q1", symbol, "R"
        if symbol == "_":
            return "q2", "1", "L"

    # q2: go back to start
    if state == "q2":
        if symbol in ("1", "X"):
            return "q2", symbol, "L"
        if symbol == "_":
            return "q0", "_", "R"

    raise RuntimeError("Undefined transition")


double_tm = TuringMachine(
    transition_function=double_delta,
    start_state="q0",
    accept_states={"q_accept"},
    reject_states=set()
)
