class TuringMachine:
    def __init__(self, transition_function, start_state, accept_states, reject_states):
        self.delta = transition_function
        self.start_state = start_state
        self.accept_states = accept_states
        self.reject_states = reject_states

    def run(self, input_string, max_steps=10_000):
        tape = list(input_string)
        head = 0
        state = self.start_state

        steps = 0
        while steps < max_steps:
            steps += 1

            if state in self.accept_states:
                return tape, "accept"
            if state in self.reject_states:
                return tape, "reject"

            # === 核心修复点 ===
            if head < 0:
                tape.insert(0, "_")
                head = 0

            if head >= len(tape):
                tape.append("_")

            symbol = tape[head]

            state, write, move = self.delta(state, symbol)
            tape[head] = write

            if move == "R":
                head += 1
            elif move == "L":
                head -= 1
            elif move == "N":
                pass
            else:
                raise ValueError("Invalid move")

        raise RuntimeError("TM did not halt within max_steps")

