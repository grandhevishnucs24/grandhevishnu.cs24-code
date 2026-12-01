"""Forward chaining for function-free, range-restricted Horn rules."""
from itertools import product


def is_variable(term):
    return term.startswith("?")


def ground(atom, bindings):
    predicate, *args = atom
    return (predicate, *(bindings.get(arg, arg) for arg in args))


def forward_chain(facts, rules, query):
    known = set(facts)
    atoms = list(facts) + [query]
    for premises, conclusion in rules:
        atoms.extend([*premises, conclusion])
    constants = sorted({term for atom in atoms for term in atom[1:]
                        if not is_variable(term)})
    proof = []
    while query not in known:
        derived = set()
        for premises, conclusion in rules:
            variables = sorted({term for atom in premises for term in atom[1:]
                                if is_variable(term)})
            for values in product(constants, repeat=len(variables)):
                bindings = dict(zip(variables, values))
                grounded = tuple(ground(atom, bindings) for atom in premises)
                if all(atom in known for atom in grounded):
                    fact = ground(conclusion, bindings)
                    if fact not in known and fact not in derived:
                        derived.add(fact)
                        proof.append((fact, grounded))
        if not derived:
            break
        known.update(derived)
    return query in known, proof


if __name__ == "__main__":
    facts = {("Parent", "Alice", "Bob"), ("Parent", "Bob", "Cara")}
    rules = [
        ([("Parent", "?x", "?y")], ("Ancestor", "?x", "?y")),
        ([("Parent", "?x", "?y"), ("Ancestor", "?y", "?z")],
         ("Ancestor", "?x", "?z")),
    ]
    query = ("Ancestor", "Alice", "Cara")
    print("Facts:", sorted(facts))
    entailed, proof = forward_chain(facts, rules, query)
    for fact, premises in proof:
        print(f"{premises} -> {fact}")
    print(f"KB entails {query}: {entailed}")
