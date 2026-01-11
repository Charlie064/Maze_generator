import random
wall_symbol = "██"
class Maze():
    def __init__(self, x_width, y_width):
        self.x_width = x_width
        self.y_width = y_width
        self.maze_matrix = []
        self.starting_node = ()
        self.goal_node = ()
        self.starting_edge = ""
        self.goal_edge = ""
        self.current_node = ()
        self.move_count = 0
        self.backtracks = 0
        self.path = []
        self.total_path = []
        self.init_board()

    def init_board(self):
        self.maze_matrix = [[Node(r,c) for c in range(self.x_width)] for r in range(self.y_width)]
        start, self.starting_edge = self.create_edge_coord()
        goal, self.goal_edge = self.create_edge_coord()
        while start == goal:
            goal, _ = self.create_edge_coord()
        self.starting_node = [start[0], start[1]]
        self.goal_node = [goal[0], goal[1]]
        self.current_node = self.starting_node
        self.move_to(start)
        self.maze_matrix[goal[1]][goal[0]].is_visited = True    # Do not go to node initially
        self.maze_matrix[start[1]][start[0]].node_state = "S"
        self.maze_matrix[goal[1]][goal[0]].node_state = "G"
  
    def __str__(self):
        printed_matrix = [[wall_symbol for _ in range((self.x_width*2)+1)] for _ in range((self.y_width*2)+1)]
        for y in range(self.y_width):
            for x in range(self.x_width):
                node = self.maze_matrix[y][x]   #extract node object
                px = x*2+1
                py = y*2+1
                if node.node_state == "S":
                    printed_matrix[py][px] = f"{node.node_state} "
                    if self.starting_edge == "top":
                        printed_matrix[py - 1][px] = "  "
                    elif self.starting_edge == "bottom":
                        printed_matrix[py + 1][px] = "  "
                    elif self.starting_edge == "right":
                        printed_matrix[py][px + 1] = "  "
                    elif self.starting_edge == "left":
                        printed_matrix[py][px - 1] = "  "
                elif node.node_state == "G":
                    printed_matrix[py][px] = f"{node.node_state} "
                    if self.goal_edge == "top":
                        printed_matrix[py - 1][px] = "  "
                    elif self.goal_edge == "bottom":
                        printed_matrix[py + 1][px] = "  "
                    elif self.goal_edge == "right":
                        printed_matrix[py][px + 1] = "  "
                    elif self.goal_edge == "left":
                        printed_matrix[py][px - 1] = "  "

                else:
                    if [x, y] in self.total_path:
                        printed_matrix[py][px] = "  "

                if node.connections["N"] is True:
                    printed_matrix[py - 1][px] = "  "
                if node.connections["S"] is True:
                    printed_matrix[py + 1][px] = "  "
                if node.connections["E"] is True:
                    printed_matrix[py][px + 1] = "  "
                if node.connections["W"] is True:
                    printed_matrix[py][px - 1] = "  "
                
                #if (x, y) == (self.current_node[0], self.current_node[1]):
                #    printed_matrix[py][px] = "C "

        maze_string = ""
        for row in printed_matrix:
            maze_string += f"{"".join(row)}\n"


        #print graph
        #for r in range(self.y_width):
        #    maze_string += "\n"
        #    for c in range(self.x_width):
        #        maze_string += " "
        #        maze_string += self.maze_matrix[r][c].node_state
        return maze_string
    
    def neighbors(self, coord):
        offsets = [(1,0), (0,1), (-1,0), (0,-1)]
        neighbors = []
        for offset in offsets:
            neighbor = [coord[0] + offset[0], coord[1] + offset[1]]
            if neighbor[0] in range(0, self.x_width) and neighbor[1] in range(0, self.y_width):
                neighbors.append(neighbor)
        return neighbors

    def free_neighbors(self, coord):
        free_neighbors = []
        neighbors = self.neighbors(coord)
        for neighbor in neighbors:
            if not (self.maze_matrix[neighbor[1]][neighbor[0]].is_visited):
                free_neighbors.append(neighbor)
        random.shuffle(free_neighbors)
        return free_neighbors

    def connections(self, coord):
        return self.maze_matrix[coord[1]][coord[0]].connections

    def is_solved(self):
        if self.move_count == self.x_width*self.y_width: 
            return True 
        else: 
            return False
            
    def backtrack(self):
        self.path.pop()
        self.current_node = self.path[-1]
        self.backtracks += 1
        #print("BACKTRACKING")

    def move_to(self, next_node):
        #print(f"Moving to: {next_node}")
        #print(self)
        self.path.append(next_node)
        self.total_path.append(next_node)
        self.move_count += 1
        next_node_obj = self.maze_matrix[next_node[1]][next_node[0]]
        current_node_obj = self.maze_matrix[self.current_node[1]][self.current_node[0]]
        next_node_obj.is_visited = True
        next_node_obj.is_connected = True
        if not next_node_obj.node_state == "G":
            next_node_obj.node_state = str(self.move_count)
        #update connections dictionary for current node and next node
        if next_node[1] > self.current_node[1]:
            next_node_obj.connections["N"] = True
            current_node_obj.connections["S"] = True
        elif next_node[1] < self.current_node[1]:
            next_node_obj.connections["S"] = True
            current_node_obj.connections["N"] = True
        elif next_node[0] > self.current_node[0]:
            next_node_obj.connections["W"] = True
            current_node_obj.connections["E"] = True
        elif next_node[0] < self.current_node[0]:
            next_node_obj.connections["E"] = True
            current_node_obj.connections["W"] = True
        self.current_node = next_node

    def add_solutions(self, nSolutions):
        if nSolutions <= 1:
            return 
        added_solutions = 0
        attempts = 0
        max_attempts = 10000
        while added_solutions < nSolutions - 1 and attempts < max_attempts:
            #print(attempts)
            attempts += 1
            rand_x = random.randint(0, self.x_width - 1)
            rand_y = random.randint(0, self.y_width - 1)
            random_node = self.maze_matrix[rand_y][rand_x]
            if not random_node.is_connected:
                continue

            neighbors = {
                "N": (rand_x, rand_y - 1),
                "S": (rand_x, rand_y + 1),
                "E": (rand_x + 1, rand_y),
                "W": (rand_x - 1, rand_y)
            }

            directions = list(neighbors.keys())
            random.shuffle(directions)
            for direction in directions:
                nx, ny = neighbors[direction]
                if not (0 <= nx < self.x_width and 0 <= ny < self.y_width):
                    continue

                neighbor = self.maze_matrix[ny][nx]
                if not neighbor.is_connected:
                    continue
                if random_node.connections[direction] is True:
                    continue
                random_node.connections[direction] = True
                if direction == "N":
                    neighbor.connections["S"] = True 
                elif direction == "S":
                    neighbor.connections["N"] = True 
                elif direction == "E":
                    neighbor.connections["W"] = True 
                elif direction == "W":
                    neighbor.connections["E"] = True 
                added_solutions += 1
                #print(f"Adding solution between ({rand_x}, {rand_y}) and ({nx}, {ny})")
                #print(added_solutions)
                #print(self)
                break

    def connect_goal_node(self):
        if not self.move_count == self.x_width*self.y_width - 1:
            return
        total_path = self.total_path.copy()
        while True:
            #print(self)
            self.maze_matrix[self.goal_node[1]][self.goal_node[0]].is_visited = False
            self.current_node = total_path[-1]
            valid_moves = self.free_neighbors(self.current_node)
            if valid_moves:
                self.move_to(valid_moves[0])
                break
            total_path.pop()

    def generate_maze(self, nSolutions = 1):
        while not self.is_solved():
            self.connect_goal_node()
            valid_moves = self.free_neighbors(self.current_node)
            if not valid_moves:
                self.backtrack()
                continue
            self.move_to(valid_moves[0])
        self.add_solutions(nSolutions)

    def create_edge_coord(self):
        edge = ["top", "bottom", "left", "right"]
        edge = random.choice(edge)
        if edge == "top":
            return (random.randint(0,self.x_width - 1), 0), edge
        elif edge == "bottom":
            return (random.randint(0,self.x_width - 1), self.y_width - 1), edge
        elif edge == "left":
            return (0, random.randint(0,self.y_width - 1)), edge
        elif edge == "right":
            return (self.x_width - 1, random.randint(0, self.y_width - 1)), edge


class Node():
    def __init__(self, x, y):
        self.x = x
        self.y = y
        self.node_state = wall_symbol
        self.is_visited = False
        self.is_connected = False
        self.connections = {
            "N": False,
            "S": False,
            "E": False,
            "W": False
        }
        self.parent = None
        self.action = None

    def __str__(self):
        return f"{self.node_state}"

    def coordinates(self):
        return (self.x, self.y)

def main():
    maze = Maze(20,20)
    maze.generate_maze(nSolutions = 200)
    print(maze)
    print(f"Backtracks: {maze.backtracks}")

if __name__ == "__main__":
    main()