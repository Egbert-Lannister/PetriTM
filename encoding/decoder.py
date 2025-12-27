from collections import Counter

def unary_decoder(tape) -> dict:
    """
    tape: list of symbols, e.g. ['1','1','1','1']
    returns: { place_id -> Counter }
    """
    c = Counter()
    for symbol in tape:
        if symbol == "1":
            c["1"] += 1

    return {
        "P_out": c
    }
