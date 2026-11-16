
from itertools import product

def tt_entails(kb, query, symbols):

    print("\nTRUTH TABLE")
    print("=" * 95)

    print(f"{'P':<8} {'Q':<8} {'R':<8} "
          f"{'Q->P':<10} {'P->~Q':<10} "
          f"{'Q OR R':<10} {'KB':<10} {'Query':<10}")

    print("=" * 95)

    entails = True

    for values in product([True, False], repeat=len(symbols)):

        model = dict(zip(symbols, values))

        P = model['P']
        Q = model['Q']
        R = model['R']

        # Individual expressions
        exp1 = not Q or P       # Q -> P
        exp2 = not P or not Q   # P -> NOT Q
        exp3 = Q or R           # Q OR R

        # Knowledge Base
        kb_result = kb(model)

        # Query
        query_result = query(model)

        print(f"{str(P):<8} {str(Q):<8} {str(R):<8} "
              f"{str(exp1):<10} {str(exp2):<10} "
              f"{str(exp3):<10} {str(kb_result):<10} "
              f"{str(query_result):<10}")

        if kb_result and not query_result:
            entails = False

    print("=" * 95)

    return entails


# Knowledge Base:
# (Q -> P) OR (P -> NOT Q) OR (Q OR R)

def kb(model):

    P = model['P']
    Q = model['Q']
    R = model['R']

    return ((not Q or P) or
            (not P or not Q) or
            (Q or R))


# Query: R

def query(model):
    return model['R']


symbols = ['P', 'Q', 'R']

if tt_entails(kb, query, symbols):
    print("\nQuery is entailed by Knowledge Base")
else:
    print("\nQuery is NOT entailed by Knowledge Base")
