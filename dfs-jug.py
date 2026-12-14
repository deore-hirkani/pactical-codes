CAPACITY_4 = 4
CAPACITY_3 = 3

START = (0, 0)

def successors(state):
    x, y = state
    moves = [
        ("Fill 4 litre jug", (4, y)),
        ("Fill 3 litre jug", (x, 3)),
        ("Empty 4 litre jug", (0, y)),
        ("Empty 3 litre jug", (x, 0)),

    ("Pour from 4L to 3L",
        (x - min(x, 3-y), y + min(x, 3-y))),
    ("Pour from 3L to 4L",
        (x + min(y, 4-x), y - min(y, 4-x)))
    ]

    return [(a,s) for a, s in moves if s != state]

def dfs(start):
    stack = [start]
    stack = [(0, 0)]
    visited = set()

    parent = {start: None}
    actions = {}
    while stack:
        state = stack.pop()
        if state in visited:
            continue
        visited.add(state)
        if state[0] == 2:
            path = []
            while state is not None:
                path.append(state)
                state = parent[state]
            path.reverse()
            return path, actions

        for action, next_state in successors(state):
            if next_state not in parent and next_state not in visited:
                parent[next_state] = state
                actions[next_state] = action
                stack.append(next_state)
    return None, None
print("Water Jug Problem using DFS")
print("Jug capacities : 4 litres and 3 litres")
print("Initial state:",START)

path, actions = dfs(START)

if path is None:
    print("No solution exists")
else:
    print("Solution exists")

    for i, state in enumerate(path):
        if i==0:
            print(f"Step {i}, State: {state} ---> Start")
        else:
            print(f"Step {i}, State: {state} ({actions[state]})")
