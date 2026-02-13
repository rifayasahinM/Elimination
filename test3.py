from collections import defaultdict
import copy


# ----------------------------
# Helper: Print Grammar
# ----------------------------
def print_grammar(grammar, title):
    print("\n" + title)
    for nt in grammar:
        print(f"{nt} -> {' | '.join(grammar[nt])}")


# ----------------------------
# Remove Immediate Left Recursion
# ----------------------------
def remove_immediate_left_recursion(grammar, A):
    productions = grammar[A]
    alpha = []
    beta = []

    for prod in productions:
        if prod.startswith(A):
            alpha.append(prod[len(A):])
        else:
            beta.append(prod)

    if not alpha:
        return grammar

    A_dash = A + "'"
    grammar[A] = [b + A_dash for b in beta]
    grammar[A_dash] = [a + A_dash for a in alpha] + ["ε"]

    return grammar


# ----------------------------
# Remove Indirect Left Recursion
# ----------------------------
def remove_left_recursion(grammar):
    non_terminals = list(grammar.keys())

    for i in range(len(non_terminals)):
        Ai = non_terminals[i]

        for j in range(i):
            Aj = non_terminals[j]
            new_productions = []

            for prod in grammar[Ai]:
                if prod.startswith(Aj):
                    for prod2 in grammar[Aj]:
                        new_productions.append(prod2 + prod[len(Aj):])
                else:
                    new_productions.append(prod)

            grammar[Ai] = new_productions

        grammar = remove_immediate_left_recursion(grammar, Ai)

    return grammar


# ----------------------------
# Left Factoring
# ----------------------------
def left_factoring(grammar):
    new_grammar = copy.deepcopy(grammar)

    for A in list(grammar.keys()):
        productions = grammar[A]
        prefix_dict = defaultdict(list)

        for prod in productions:
            prefix = prod[0]
            prefix_dict[prefix].append(prod)

        for prefix in prefix_dict:
            group = prefix_dict[prefix]
            if len(group) > 1:
                A_dash = A + "_fact"
                new_grammar[A] = [prefix + A_dash]
                new_grammar[A_dash] = []

                for prod in group:
                    suffix = prod[1:] if len(prod) > 1 else "ε"
                    new_grammar[A_dash].append(suffix)

    return new_grammar


# ----------------------------
# MAIN PROGRAM
# ----------------------------
if __name__ == "__main__":

    # Example Grammar (Change this for testing)
    grammar = {
        "E": ["E+T", "T"],
        "T": ["T*F", "F"],
        "F": ["(E)", "id"]
    }

    print_grammar(grammar, "Original Grammar")

    # Remove Left Recursion (Indirect + Immediate)
    grammar_no_lr = remove_left_recursion(copy.deepcopy(grammar))
    print_grammar(grammar_no_lr, "After Removing Left Recursion")

    # Left Factoring
    grammar_factored = left_factoring(grammar_no_lr)
    print_grammar(grammar_factored, "After Left Factoring")

    print("\nNote: Ambiguity must be resolved manually by redesigning grammar (operator precedence/associativity).")
