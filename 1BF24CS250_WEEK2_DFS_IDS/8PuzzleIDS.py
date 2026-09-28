# 8 Puzzle using IDS

initial = (
    1, 2, 3,
    0, 4, 6,
    7, 5, 8
)

goal = (
    1, 2, 3,
    4, 5, 6,
    7, 8, 0
)


def print_board(state):
    print(state[0:3])
    print(state[3:6])
    print(state[6:9])
    print()


def dls(state, moves, limit, visited):

    # Goal reached
    if state == goal:
        return moves

    # Depth limit reached
    if limit == 0:
        return None

    visited.add(state)

    blank = state.index(0)
    row = blank // 3
    col = blank % 3

    possible = []

    if row > 0:
        possible.append(("UP", blank - 3))

    if row < 2:
        possible.append(("DOWN", blank + 3))

    if col > 0:
        possible.append(("LEFT", blank - 1))

    if col < 2:
        possible.append(("RIGHT", blank + 1))

    for move, position in possible:

        new_state = list(state)

        new_state[blank], new_state[position] = \
            new_state[position], new_state[blank]

        new_state = tuple(new_state)

        if new_state not in visited:

            result = dls(
                new_state,
                moves + [move],
                limit - 1,
                visited
            )

            if result is not None:
                return result

    visited.remove(state)

    return None


def ids():

    depth = 0

    while True:

        print("Depth:", depth)

        answer = dls(
            initial,
            [],
            depth,
            set()
        )

        if answer is not None:
            return answer

        depth += 1


# Run IDS
answer = ids()

print("\nIDS SOLUTION")
print("Moves:", answer)
print("Number of moves:", len(answer))
print()

# Print states
current = initial

print("State 0")
print_board(current)

for i in range(len(answer)):

    move = answer[i]

    blank = current.index(0)

    if move == "UP":
        position = blank - 3
    elif move == "DOWN":
        position = blank + 3
    elif move == "LEFT":
        position = blank - 1
    else:
        position = blank + 1

    new_state = list(current)

    new_state[blank], new_state[position] = \
        new_state[position], new_state[blank]

    current = tuple(new_state)

    print("State", i + 1)
    print_board(current)