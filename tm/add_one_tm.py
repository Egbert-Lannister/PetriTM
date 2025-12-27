from tm.turing_machine import TuringMachine

def add_one_delta(state, symbol):
    if state == "q0":
        if symbol == "1":
            return "q0", "1", "R"
        if symbol == "_":
            return "q_accept", "1", "R"

    raise RuntimeError("Undefined transition")


add_one_tm = TuringMachine(
    transition_function=add_one_delta,
    start_state="q0",
    accept_states={"q_accept"},
    reject_states=set()
)

