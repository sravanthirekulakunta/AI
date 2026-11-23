
# First Order Logic - Forward Chaining

facts = {
    ("Owns", "A", "T1"),
    ("Missile", "T1"),
    ("American", "Robert"),
    ("Enemy", "A", "America")
}

rules = [
    ([("Enemy", "x", "America")],
     ("Hostile", "x")),

    ([("Missile", "x")],
     ("Weapon", "x")),

    ([("Missile", "x"), ("Owns", "A", "x")],
     ("Sells", "Robert", "x", "A")),

    ([("American", "x"), ("Weapon", "y"),
      ("Sells", "x", "y", "z"), ("Hostile", "z")],
     ("Criminal", "x"))
]

variables = {"x", "y", "z"}


def match(pattern, fact, bindings):
    if pattern[0] != fact[0]:
        return None

    b = bindings.copy()

    for p, f in zip(pattern[1:], fact[1:]):
        if p in variables:
            if p in b and b[p] != f:
                return None
            b[p] = f
        elif p != f:
            return None

    return b


def find_matches(premises, bindings=None):
    if bindings is None:
        bindings = {}

    if not premises:
        return [bindings]

    results = []

    for fact in list(facts):
        b = match(premises[0], fact, bindings)

        if b is not None:
            results.extend(find_matches(premises[1:], b))

    return results


print("Initial Facts:")
for f in sorted(facts):
    print(f)

print("\nForward Chaining:")

while True:
    new_facts = set()

    for premises, conclusion in rules:
        for b in find_matches(premises):
            result = tuple(b.get(x, x) for x in conclusion)

            if result not in facts:
                new_facts.add(result)

    if not new_facts:
        break

    for f in sorted(new_facts):
        print("Inferred:", f)

    facts.update(new_facts)

print("\nFinal Result:")

if ("Criminal", "Robert") in facts:
    print("Robert is a Criminal.")
else:
    print("Robert is not proved to be a Criminal.")
