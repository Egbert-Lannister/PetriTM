def unary_encoder(consumed_tokens: dict) -> str:
    """
    consumed_tokens: { place_id -> Counter }
    """
    s = ""
    for counter in consumed_tokens.values():
        for token, count in counter.items():
            if token == "1":
                s += "1" * count
    return s
