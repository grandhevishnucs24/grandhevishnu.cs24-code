"""Unify terms using an occurs check. Variables start with ?."""
def variable(term):
    return isinstance(term, str) and term.startswith("?")


def substitute(term, bindings):
    if variable(term) and term in bindings:
        return substitute(bindings[term], bindings)
    if isinstance(term, tuple):
        return (term[0], *(substitute(arg, bindings) for arg in term[1:]))
    return term


def occurs(var, term):
    return var == term or (isinstance(term, tuple) and
                           any(occurs(var, arg) for arg in term[1:]))


def unify(left, right):
    bindings = {}
    pending = [(left, right)]
    while pending:
        a, b = pending.pop()
        a, b = substitute(a, bindings), substitute(b, bindings)
        if a == b:
            continue
        if variable(b) and not variable(a):
            a, b = b, a
        if variable(a):
            if occurs(a, b):
                return None
            bindings[a] = b
        elif isinstance(a, tuple) and isinstance(b, tuple):
            if a[0] != b[0] or len(a) != len(b):
                return None
            pending.extend(reversed(list(zip(a[1:], b[1:]))))
        else:
            return None
    return {var: substitute(value, bindings) for var, value in bindings.items()}


if __name__ == "__main__":
    for left, right in [
        (("Knows", "?x", ("Mother", "?x")), ("Knows", "Alice", "?y")),
        ("?x", ("Father", "?x")),
    ]:
        print("Input:", left, "and", right)
        result = unify(left, right)
        print("No unifier" if result is None else f"MGU: {result}")
