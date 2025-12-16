
from segment import Segment
from path_finding_strategy import PathFindingStrategy

class NoFoodFoundException(Exception):
            pass

def find_valid_neighbors(a_segment, snake, wall):
        valid_neighbors = []
        if a_segment.x > 0:
            valid_neighbors.append(Segment(a_segment.x - 40, a_segment.y))
        if a_segment.x < 760:
            valid_neighbors.append(Segment(a_segment.x + 40, a_segment.y))
        if a_segment.y < 760:
            valid_neighbors.append(Segment(y = a_segment.y + 40, x = a_segment.x))
        if a_segment.y > 0:
            valid_neighbors.append(Segment(y = a_segment.y - 40, x = a_segment.x))

        for a_neighbor in valid_neighbors:
            if a_neighbor in snake.segments:
                valid_neighbors.remove(a_neighbor)

        for a_neighbor in valid_neighbors:
            if a_neighbor in wall.segments:
                valid_neighbors.remove(a_neighbor)


        return valid_neighbors

class Bfs(PathFindingStrategy):
        def find_path(self, snake, food, wall):
            visited = []
            queue = []
            visited.append(snake.head)
            queue.append((snake.head, [snake.head]))

            while queue:
                a_segment, path = queue.pop(0)

                if(a_segment.x == food.x and a_segment.y == food.y):
                    snake.auto_pilot_visited = visited
                    snake.auto_pilot_path = path
                    return path
                
                valid_neighbors = find_valid_neighbors(a_segment, snake, wall)

                for a_valid_neighbor in valid_neighbors:
                    if a_valid_neighbor not in visited:
                        visited.append(a_valid_neighbor)
                        queue.append((a_valid_neighbor, path + [a_valid_neighbor]))
            raise NoFoodFoundException("No food found!")
        

class Dfs(PathFindingStrategy): 
     def find_path(self, snake, food, wall):
            visited = []
            stack = []
            visited.append(snake.head)
            stack.append((snake.head, [snake.head]))

            while stack:
                a_segment, path = stack.pop()

                if(a_segment.x == food.x and a_segment.y == food.y):
                    snake.auto_pilot_visited = visited
                    snake.auto_pilot_path = path
                    return path
                
                valid_neighbors = find_valid_neighbors(a_segment, snake, wall)

                for a_valid_neighbor in valid_neighbors:
                    if a_valid_neighbor not in visited:
                        visited.append(a_valid_neighbor)
                        stack.append((a_valid_neighbor, path + [a_valid_neighbor]))
            raise NoFoodFoundException("No food found!")
