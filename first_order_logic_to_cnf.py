"""Convert a structured FOL formula into Skolemized CNF clauses.

Atoms are ("atom", predicate, *terms). Terms are strings or function
tuples. A variable starts with ?. Binary operators are and, or, implies.
Quantifiers are ("forall"/"exists", variable, body).
"""
from itertools import count


def substitute(term, bindings):
    if isinstance(term, tuple):
        return (term[0], *(substitute(arg, bindings) for arg in term[1:]))
    return bindings.get(term, term)


def normalize(formula, fresh, bindings, universals=(), negate=False):
    op, *args = formula
    if op == "atom":
        predicate, *terms = args
        literal = (op, predicate, *(substitute(t, bindings) for t in terms))
        return ("not", literal) if negate else literal
    if op == "not":
        return normalize(args[0], fresh, bindings, universals, not negate)
    if op == "implies":
        args = [("not", args[0]), args[1]]
        op = "or"
    if op in ("and", "or"):
        if negate:
            op = "or" if op == "and" else "and"
        return (op, *(normalize(arg, fresh, bindings, universals, negate)
                      for arg in args))
    if op in ("forall", "exists"):
        variable, body = args
        number = next(fresh)
        if (op == "forall") != negate:
            replacement = f"?_v{number}"
            universals = (*universals, replacement)
        else:
            symbol = f"_sk{number}"
            replacement = (symbol, *universals) if universals else symbol
        return normalize(body, fresh, {**bindings, variable: replacement},
                         universals, negate)
    raise ValueError(f"Unknown operator: {op}")


def clauses(formula):
    op, *args = formula
    if op == "and":
        return clauses(args[0]) + clauses(args[1])
    if op == "or":
        return [left + right for left in clauses(args[0])
                for right in clauses(args[1])]
    return [[formula]]


def to_cnf(formula):
    # Input is a closed formula. Prefixes ?_v and _sk are reserved.
    return clauses(normalize(formula, count(1), {}))


def show_term(term):
    if isinstance(term, tuple):
        return term[0] + "(" + ", ".join(map(show_term, term[1:])) + ")"
    return term


def show_literal(literal):
    if literal[0] == "not":
        return "NOT " + show_literal(literal[1])
    return show_term(literal[1:])


if __name__ == "__main__":
    print("Input: forall x (Student(x) -> exists y (Book(y) AND Reads(x,y)))")
    formula = ("forall", "?x", ("implies", ("atom", "Student", "?x"),
               ("exists", "?y", ("and", ("atom", "Book", "?y"),
                                ("atom", "Reads", "?x", "?y")))))
    print("CNF (remaining variables are universally quantified):")
    for clause in to_cnf(formula):
        print("(" + " OR ".join(map(show_literal, clause)) + ")")
