from typing import List
from core.marking import Marking
from core.transition import Transition
from engine.firing import fire_transition

class PetriNet:
    def __init__(
        self,
        places: List[str],
        transitions: List[Transition],
        initial_marking: Marking
    ):
        self.places = places
        self.transitions = transitions
        self.marking = initial_marking

    def enabled_transitions(self) -> List[Transition]:
        return [
            t for t in self.transitions
            if t.is_enabled(self.marking)
        ]

    def fire(self, transition: Transition):
        if transition not in self.transitions:
            raise ValueError("Transition not part of this net")

        self.marking = fire_transition(self.marking, transition)

    def step(self):
        enabled = self.enabled_transitions()
        if not enabled:
            raise RuntimeError("Deadlock: no enabled transitions")

        # 最简单的 nondeterministic choice
        t = enabled[0]
        self.fire(t)

        return t
