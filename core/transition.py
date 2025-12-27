from typing import Dict, Callable
from collections import Counter

class Transition:
    def __init__(
        self,
        tid: str,
        input_arcs: Dict[str, Counter],   # p -> required tokens
        output_places: list,
        tm,                                # associated Turing Machine
        encoder,
        decoder
    ):
        self.tid = tid
        self.input_arcs = input_arcs
        self.output_places = output_places
        self.tm = tm
        self.encoder = encoder
        self.decoder = decoder

    def is_enabled(self, marking) -> bool:
        for place, required in self.input_arcs.items():
            if not (marking.multiset(place) >= required):
                return False
        return True
