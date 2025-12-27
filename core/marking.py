from collections import Counter
from typing import Hashable

Token = Hashable  # token ∈ Σ

class Marking:
    def __init__(self):
        self.tokens = {}  # place_id -> Counter(tokens)

    def add(self, place_id: str, token: Token, count: int = 1):
        self.tokens.setdefault(place_id, Counter())
        self.tokens[place_id][token] += count

    def remove(self, place_id: str, token: Token, count: int = 1):
        if self.tokens[place_id][token] < count:
            raise ValueError("Not enough tokens")
        self.tokens[place_id][token] -= count
        if self.tokens[place_id][token] == 0:
            del self.tokens[place_id][token]

    def multiset(self, place_id: str) -> Counter:
        return self.tokens.get(place_id, Counter())

    def copy(self):
        m = Marking()
        for p, c in self.tokens.items():
            m.tokens[p] = c.copy()
        return m
