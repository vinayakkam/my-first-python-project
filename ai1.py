#7
rules={"A":"B","B":"C","C":"D"}
facts={"A"}
while True:
    new_facts={rules[f]  for f in facts if f in rules}-facts
    if not new_facts:
        break
    facts.update(new_facts)
    print("Inferred:",new_facts)
print("Final Facts:",facts)
rules={"D":"C","C":"B","B":"A"}
facts={"A"}
def backward(goal):
    return goal in facts or (goal in rules and backward(rules[goal]))
print("Goal Proven!"if backward("D")else "Goal not Proven!")
#10
import webbrowser
def search():
    query = input("Enter your search query:")
    webbrowser.open("https://www.google.com/search?q={}".format(query))
search()
#11
import random
number=random.randint(1,100)
attempts=0
print("Guess a number between 1 to 100.")
while True:
    guess=input("Enter your guess:")
    if not guess.isdigit():
        print("Guess not a number.")
        continue
    guess=int(guess)
    attempts += 1
    if guess < number:
        print("Your guess is too low.")
    elif guess > number:
        print("Your guess is too high.")
    else:
        print("You guessed it in {} attempts.".format(attempts))
        break
#8
def negate(l):
    return l[1:] if l.startswith("-") else "-"+l
def resolove(c1,c2):
    for lit in c1:
        if negate(lit) in c2:
            return (c1-{lit})|(c2-{negate(lit)})or{"$"}
    return None
c1={"P","-Q"}
c2={"Q"}
n_c=resolove(c1,c2)
print("Resolve Clause:",n_c)
if n_c=={"$"}:
    print("Contradiction found! Theorem Proved.")
#6
def tsp_nn(graph):
    N = len(graph)
    path = [0]
    visited = {0}

    for _ in range(N - 1):
        last = path[-1]

        next_city = min(
            (graph[last][j], j)
            for j in range(N)
            if j not in visited
        )[1]

        path.append(next_city)
        visited.add(next_city)

    path.append(0)
    return path


graph = [
    [0, 29, 20, 21],
    [29, 0, 15, 17],
    [20, 15, 0, 28],
    [21, 17, 28, 0]
]

print("TSP Path :", tsp_nn(graph))
#4
class Graph:
    def __init__(self):
        self.g = {}
        self.h = {}

    def add_edge(self, u, v):
        self.g[u] = v

    def set_heuristic(self, h):
        self.h = h

    def ao_star(self, node):

        # Goal node
        if node not in self.g:
            return self.h[node], [node]

        best_cost = float("inf")
        best_path = []

        # Try every solution set
        for solution_set in self.g[node]:

            total_cost = 0
            total_path = [node]

            for child in solution_set:
                cost, path = self.ao_star(child)
                total_cost += cost
                total_path += path

            if total_cost < best_cost:
                best_cost = total_cost
                best_path = total_path

        return best_cost, best_path


# Example
g = Graph()

g.add_edge('A', [['B', 'C'], ['D']])
g.add_edge('B', [['E'], ['F']])
g.add_edge('C', [['G']])

g.set_heuristic({
    'A': 1,
    'B': 2,
    'C': 2,
    'D': 4,
    'E': 1,
    'F': 3,
    'G': 2
})

cost, path = g.ao_star('A')

print("Best Cost:", cost)
print("Best Path:", path)
#1
def dfs(j1, j2, target, visited, path):

    # If already visited
    if (j1, j2) in visited:
        return False

    # Mark visited
    visited.add((j1, j2))
    path.append((j1, j2))

    # Goal condition
    if j1 == target or j2 == target:
        return True

    # Recursive DFS calls
    return (
        dfs(4, j2, target, visited, path) or          # Fill jug1
        dfs(j1, 3, target, visited, path) or          # Fill jug2
        dfs(0, j2, target, visited, path) or          # Empty jug1
        dfs(j1, 0, target, visited, path) or          # Empty jug2

        # Pour jug1 -> jug2
        dfs(
            max(0, j1 - (3 - j2)),
            min(3, j1 + j2),
            target,
            visited,
            path
        ) or

        # Pour jug2 -> jug1
        dfs(
            min(4, j1 + j2),
            max(0, j2 - (4 - j1)),
            target,
            visited,
            path
        )
    )


# Main program
path = []

if dfs(0, 0, 2, set(), path):
    print("Solution :", path)
else:
    print("No Solution")
#9
board = [" "] * 9


def show():
    print(board[0], board[1], board[2])
    print(board[3], board[4], board[5])
    print(board[6], board[7], board[8])


player = "X"

for i in range(9):

    show()

    pos = int(input("Enter position (0-8): "))

    if board[pos] == " ":
        board[pos] = player
    else:
        print("Already taken")
        continue

    # Check winning condition
    if (
        (board[0] == board[1] == board[2] == player) or
        (board[3] == board[4] == board[5] == player) or
        (board[6] == board[7] == board[8] == player) or
        (board[0] == board[3] == board[6] == player) or
        (board[1] == board[4] == board[7] == player) or
        (board[2] == board[5] == board[8] == player) or
        (board[0] == board[4] == board[8] == player) or
        (board[2] == board[4] == board[6] == player)
    ):

        show()
        print(player, "wins!")
        break

    # Change player
    if player == "X":
        player = "O"
    else:
        player = "X"

else:
    show()
    print("Draw!")
