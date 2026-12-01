"""Use truth-table enumeration to test KB entails query."""
from itertools import product


def check_entailment(symbols, knowledge_base, query):
    counterexample = None
    print("  ".join([*symbols, "KB", "Query"]))
    for values in product((False, True), repeat=len(symbols)):
        model = dict(zip(symbols, values))
        kb_true = all(sentence(model) for sentence in knowledge_base)
        query_true = query(model)
        print("  ".join("T" if value else "F"
                        for value in (*values, kb_true, query_true)))
        if kb_true and not query_true and counterexample is None:
            counterexample = model
    return counterexample is None, counterexample


if __name__ == "__main__":
    kb = [lambda m: m["P"], lambda m: not m["P"] or m["Q"]]
    print("KB = {P, P -> Q}")
    for name in ("Q", "R"):
        print(f"\nQuery: {name}")
        entailed, counterexample = check_entailment(
            ["P", "Q", "R"], kb, lambda m: m[name])
        print("Entailed:", entailed)
        if counterexample is not None:
            print("Counterexample:", counterexample)
