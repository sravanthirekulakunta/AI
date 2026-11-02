
# Week-4: Hill Climbing for 4-Queens Problem
# Using Random Restart to Escape Local Minima

import random

N = 4

# Calculate number of attacking queen pairs
def calculate_cost(board):
    cost = 0

    for i in range(N):
        for j in range(i + 1, N):
            if (board[i] == board[j] or
                abs(board[i] - board[j]) == abs(i - j)):
                cost += 1

    return cost



# Generate exactly 6 neighboring states
def get_neighbors(board):
    neighbors = []

    for i in range(N):
        for j in range(i + 1, N):

            new_board = board.copy()

            # Swap positions of two queens
            new_board[i], new_board[j] = new_board[j], new_board[i]

            neighbors.append(new_board)

    return neighbors


# Display chessboard
def display_board(board):
    for row in range(N):
        for col in range(N):
            if board[col] == row:
                print("Q", end=" ")
            else:
                print(".", end=" ")
        print()


# Hill Climbing Algorithm
def hill_climbing(board):

    restart = 0

    while True:

        print("\n================================")
        print("Starting State:", board)

        while True:

            current_cost = calculate_cost(board)

            print("\nCurrent State:", board)
            print("Current Cost:", current_cost)

            if current_cost == 0:
                print("\nGoal State Reached!")
                return board

            neighbors = get_neighbors(board)

            best_neighbor = None
            best_cost = current_cost

            print("\nNeighbor States and Costs:")

            for neighbor in neighbors:
                cost = calculate_cost(neighbor)

                print(neighbor, "Cost =", cost)

                if cost < best_cost:
                    best_cost = cost
                    best_neighbor = neighbor

            # Move to better neighbor
            if best_neighbor is not None:

                board = best_neighbor
                print("\nMoving to Best Neighbor:", board)

            else:
                # Local minimum reached
                print("\nLocal Minimum Reached!")
                print("Restarting with a new random state...")

                break

        # Random restart
        restart += 1
        print("\nRestart Number:", restart)

        board = [random.randint(0, N - 1)
                 for _ in range(N)]


# Main Program
print("HILL CLIMBING - 4 QUEENS PROBLEM")

print("\nEnter initial positions of 4 queens")
print("Enter row positions between 0 and 3")

initial_board = []

for i in range(N):

    while True:
        row = int(input("Enter position of Queen " +
                        str(i + 1) + ": "))

        if 0 <= row < N:
            initial_board.append(row)
            break

        print("Invalid input! Enter between 0 and 3.")

print("\nInitial Board:")
display_board(initial_board)

# Run Hill Climbing
solution = hill_climbing(initial_board)

# Display final solution
print("\n================================")
print("FINAL SOLUTION")

display_board(solution)

print("\nSolution Configuration:", solution)
print("Final Cost:", calculate_cost(solution))
print("Goal State Reached Successfully!")
