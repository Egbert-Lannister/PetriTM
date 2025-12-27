from core.transition import Transition

def fire_transition(marking, transition: Transition):
    if not transition.is_enabled(marking):
        raise RuntimeError("Transition not enabled")

    # Step 1: consume tokens
    m1 = marking.copy()
    consumed = {}
    for place, required in transition.input_arcs.items():
        for token, count in required.items():
            m1.remove(place, token, count)
        consumed[place] = required

    # Step 2: TM execution
    input_string = transition.encoder(consumed)
    tape, status = transition.tm.run(input_string)

    # Step 3: produce tokens
    produced = transition.decoder(tape)
    for place, counter in produced.items():
        for token, count in counter.items():
            m1.add(place, token, count)

    return m1
