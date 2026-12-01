"""Evaluate a minimax game tree represented by nested lists."""
from math import inf


def alpha_beta(tree, maximizing, alpha=-inf, beta=inf):
    if isinstance(tree, int):
        print("Visited leaf:", tree)
        return tree
    value = -inf if maximizing else inf
    for index, child in enumerate(tree):
        score = alpha_beta(child, not maximizing, alpha, beta)
        if maximizing:
            value = max(value, score)
            alpha = max(alpha, value)
        else:
            value = min(value, score)
            beta = min(beta, value)
        if alpha >= beta:
            remaining = len(tree) - index - 1
            if remaining:
                print(f"Pruned {remaining} remaining branch(es)")
            break
    return value


if __name__ == "__main__":
    tree = [[3, 5], [2, 9], [4, 6]]
    print("Game tree:", tree)
    print("Optimal minimax value:", alpha_beta(tree, True))
