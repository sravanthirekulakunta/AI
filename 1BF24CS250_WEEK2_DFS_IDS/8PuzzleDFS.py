# 8 Puzzle using DFS

initial = (
    1, 2, 3,
    4, 5, 6,
    0, 7, 8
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


def dfs():
    stack = [(initial, [])]
    visited = set()

    while stack:

        state, moves = stack.pop()

        if state in visited:
            continue

        visited.add(state)

        # Goal reached
        if state == goal:
            return moves

        blank = state.index(0)
        row = blank // 3
        col = blank % 3

        # Possible moves
        possible = []

        if row > 0:
            possible.append(("UP", blank - 3))

        if row < 2:
            possible.append(("DOWN", blank + 3))

        if col > 0:
            possible.append(("LEFT", blank - 1))

        if col < 2:
            possible.append(("RIGHT", blank + 1))

        # Add new states to stack
        for move, position in possible:

            new_state = list(state)

            new_state[blank], new_state[position] = \
                new_state[position], new_state[blank]

            new_state = tuple(new_state)

            if new_state not in visited:
                stack.append((new_state, moves + [move]))

    return None


# Run DFS
answer = dfs()

if answer:
    print("DFS Solution")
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

else:
    print("No solution")