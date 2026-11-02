
import random
import math

N = 8

# Calculate cost (attacking queen pairs)
def calculate_cost(board):
    cost = 0

    for i in range(N):
        for j in range(i + 1, N):
            if abs(board[i] - board[j]) == abs(i - j):
                cost += 1

    return cost


# Generate neighbor by swapping two queens
def get_neighbor(board):
    new_board = board.copy()

    i, j = random.sample(range(N), 2)

    new_board[i], new_board[j] = new_board[j], new_board[i]

    return new_board


# Simulated Annealing
def simulated_annealing():

    attempts = 0

    while True:
        attempts += 1

        # Random initial state
        board = list(range(N))
        random.shuffle(board)

        current_cost = calculate_cost(board)

        temperature = 100
        cooling_rate = 0.995
        min_temperature = 0.01

        iterations = 0

        while temperature > min_temperature and iterations < 10000:

            if current_cost == 0:
                return board, attempts, iterations

            new_board = get_neighbor(board)
            new_cost = calculate_cost(new_board)

            delta = new_cost - current_cost

            # Accept better or probabilistically worse states
            if delta <= 0 or random.random() < math.exp(-delta / temperature):
                board = new_board
                current_cost = new_cost

            temperature *= cooling_rate
            iterations += 1

        if current_cost == 0:
            return board, attempts, iterations


# Display chessboard
def display_board(board):
    for row in range(N):
        for col in range(N):
            if board[col] == row:
                print("Q", end=" ")
            else:
                print(".", end=" ")
        print()


# Main Program
print("SIMULATED ANNEALING - 8 QUEENS")

solution, attempts, iterations = simulated_annealing()

print("\nInitial Search Attempts:", attempts)
print("Iterations:", iterations)

print("\nFinal Solution:")
display_board(solution)

print("\nSolution:", solution)
print("Final Cost:", calculate_cost(solution))

print("\nGOAL STATE REACHED!")
