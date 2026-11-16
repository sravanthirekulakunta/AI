
from itertools import product

def tt_entails(kb, query, symbols):

    print("\nTRUTH TABLE")
    print("=" * 90)

    print(f"{'P':<8} {'Q':<8} {'R':<8} "
          f"{'Q->P':<10} {'P->~Q':<10} "
          f"{'Q OR R':<10} {'KB':<10} {'Query':<10}")

    print("=" * 90)

    entails = True

    for values in product([True, False], repeat=len(symbols)):

        model = dict(zip(symbols, values))

        P = model['P']
        Q = model['Q']
        R = model['R']

        # Individual expressions
        exp1 = not Q or P
        exp2 = not P or not Q
        exp3 = Q or R

        kb_result = kb(model)
        query_result = query(model)

        print(f"{str(P):<8} {str(Q):<8} {str(R):<8} "
              f"{str(exp1):<10} {str(exp2):<10} "
              f"{str(exp3):<10} {str(kb_result):<10} "
              f"{str(query_result):<10}")

        if kb_result and not query_result:
            entails = False

    print("=" * 90)

    return entails


# KB = (Q -> P) AND (P -> NOT Q) AND (Q OR R)

def kb(model):

    P = model['P']
    Q = model['Q']
    R = model['R']

    return ((not Q or P) and
            (not P or not Q) and
            (Q or R))


# Query = R

def query(model):
    return model['R']


symbols = ['P', 'Q', 'R']

if tt_entails(kb, query, symbols):
    print("\nQuery is entailed by Knowledge Base")
else:
    print("\nQuery is NOT entailed by Knowledge Base")
