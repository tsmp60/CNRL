import heapq


def manhattan_distance(first_cell, second_cell):
    row_difference = abs(first_cell[0] - second_cell[0])
    column_difference = abs(first_cell[1] - second_cell[1])
    return row_difference + column_difference

def get_neighbors(world, current_cell):
    row, column = current_cell

    possible_neighbors = [
        (row - 1, column),
        (row + 1, column),
        (row, column - 1),
        (row, column + 1),
    ]

    walkable_neighbors = []
    for neighbor_cell in possible_neighbors:
        if world.is_walkable(neighbor_cell):
            walkable_neighbors.append(neighbor_cell)

    return walkable_neighbors

    # [row - 1] -> one cell up
    # [row + 1] -> one cell down
    # [column - 1] -> one cell left
    # [column + 1] -> one cell right
    # just so you know


def reconstruct_path(came_from, current_cell):
    route = [current_cell]

    while current_cell in came_from:
        current_cell = came_from[current_cell]
        route.append(current_cell)

    route.reverse()
    return route

    
def find_path(world, start_cell, goal_cell):
    if not world.is_walkable(start_cell):
        return []
    if not world.is_walkable(goal_cell):
        return []

    frontier = []
    starting_priority = manhattan_distance(start_cell, goal_cell)
    heapq.heappush(frontier, (starting_priority, 0, start_cell))

    came_from = {}
    cost_so_far = {start_cell: 0}

    while frontier:
        priority, recorded_cost, current_cell = heapq.heappop(frontier)

        if recorded_cost != cost_so_far[current_cell]:
            continue

        if current_cell == goal_cell:
            return reconstruct_path(came_from, current_cell)

        for neighbor_cell in get_neighbors(world, current_cell):
            new_cost = cost_so_far[current_cell] + 1

            is_new_cell = neighbor_cell not in cost_so_far
            is_cheaper_route = (
                not is_new_cell
                and new_cost < cost_so_far[neighbor_cell]
            )

            if is_new_cell or is_cheaper_route:
                cost_so_far[neighbor_cell] = new_cost
                came_from[neighbor_cell] = current_cell

                estimated_total_cost = (
                    new_cost
                    + manhattan_distance(neighbor_cell, goal_cell)
                )
                heapq.heappush(
                    frontier,
                    (estimated_total_cost, new_cost, neighbor_cell)
                )

    return []
