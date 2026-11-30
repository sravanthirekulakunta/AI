
def alpha_beta(depth, node_index, maximizing_player,
               values, alpha, beta, max_depth):

    # Base case: leaf node
    if depth == max_depth:
        return values[node_index]

    if maximizing_player:
        best = float('-inf')

        # Visit left and right child nodes
        for i in range(2):
            val = alpha_beta(
                depth + 1,
                node_index * 2 + i,
                False,
                values,
                alpha,
                beta,
                max_depth
            )

            best = max(best, val)
            alpha = max(alpha, best)

            # Alpha-Beta pruning
            if beta <= alpha:
                break

        return best

    else:
        best = float('inf')

        for i in range(2):
            val = alpha_beta(
                depth + 1,
                node_index * 2 + i,
                True,
                values,
                alpha,
                beta,
                max_depth
            )

            best = min(best, val)
            beta = min(beta, best)

            # Alpha-Beta pruning
            if beta <= alpha:
                break

        return best


# Leaf node values
values = [3, 5, 6, 9, 1, 2, 0, -1]

# Maximum depth of the tree
max_depth = 3

# Initial alpha and beta values
alpha = float('-inf')
beta = float('inf')

result = alpha_beta(
    0, 0, True, values,
    alpha, beta, max_depth
)

print("Optimal value:", result)
