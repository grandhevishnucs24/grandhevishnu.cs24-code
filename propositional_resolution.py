"""Prove a literal query by resolving CNF clauses with its negation."""
from itertools import combinations


def negate(literal):
    return literal[1:] if literal.startswith("~") else "~" + literal


def display(clause):
    return " OR ".join(sorted(clause)) if clause else "{} (empty clause)"


def prove(kb, query):
    clauses = list(dict.fromkeys([*kb, frozenset([negate(query)])]))
    if frozenset() in clauses:
        return True
    known = set(clauses)
    while True:
        new = []
        for left, right in combinations(clauses, 2):
            for literal in sorted(left):
                opposite = negate(literal)
                if opposite not in right:
                    continue
                resolvent = (left - {literal}) | (right - {opposite})
                if resolvent in known or any(negate(x) in resolvent
                                             for x in resolvent):
                    continue
                print(f"({display(left)}) + ({display(right)}) -> "
                      f"{display(resolvent)}")
                if not resolvent:
                    return True
                known.add(resolvent)
                new.append(resolvent)
        if not new:
            return False
        clauses.extend(new)


if __name__ == "__main__":
    kb = [frozenset(["P"]), frozenset(["~P", "Q"])]
    print("KB = {P, ~P OR Q}")
    for query in ("Q", "R"):
        print(f"\nQuery {query}: add {negate(query)}")
        print("Entailed:", prove(kb, query))
