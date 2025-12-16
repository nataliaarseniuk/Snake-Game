from segment import Segment
import random
from direction import Direction
from strategy import Bfs, Dfs
from path_finding_strategy import PathFindingStrategy

class Snake:

    def __init__(self):
        #  self.x = 120
        #  self.y = 120
         self.segments = [
             Segment(40,120),
             Segment(80,120),
             Segment(120,120), # the last element is the head
         ]
         self.direction = Direction.RIGHT
         self.auto_pilot = False
         self.auto_pilot_path = []
         self.auto_pilot_visited = []
         self.strategy: PathFindingStrategy = Bfs() #bfs or dfs
    
    
    def draw(self, screen):
        # for debugginfg
        # # the visited nodes
        # for segment in self.auto_pilot_visited:
        #    pygame.draw.rect(screen, (66,135,245), (segment.x, segment.y,40,40))

        # # path
        # for segment in self.auto_pilot_path:
        #    pygame.draw.rect(screen, (252,186,3), (segment.x, segment.y,40,40))

        for segment in self.segments:
           pygame.draw.rect(screen, (0,0,0), (segment.x, segment.y,40,40))

    def set_head(self, segment):
        self.segments[-1] = segment

    def get_head(self):
        return self.segments[-1]
    

    head = property(get_head, set_head)

    def update(self, food, wall):

        for i in range(0,len(self.segments)-1):
            self.segments[i].x = self.segments[i+1].x
            self.segments[i].y = self.segments[i+1].y


        class NoValidStrategyException(Exception):
            pass

        if self.auto_pilot == True:
            if len(self.auto_pilot_path) == 0:
                if isinstance(self.strategy, Bfs):
                    Bfs().find_path(self, food, wall)
                elif isinstance(self.strategy, Dfs):
                    Dfs().find_path(self, food, wall)
                else:
                    raise NoValidStrategyException("Unknown Strategy")
            
            # path 1 is the first element of the path to the food
            if self.auto_pilot_path[1].y > self.head.y :
                self.direction = Direction.DOWN
            elif self.auto_pilot_path[1].y < self.head.y:
                self.direction = Direction.UP
            elif self.auto_pilot_path[1].x > self.head.x:
                self.direction = Direction.RIGHT
            elif self.auto_pilot_path[1].x < self.head.x:
                self.direction = Direction.LEFT
            self.auto_pilot_path.pop(0)

        # move head
        if self.direction == Direction.RIGHT:
            self.head.x += 40
        elif self.direction == Direction.LEFT:
            self.head.x -= 40
        elif self.direction == Direction.UP:
            self.head.y -= 40
        elif self.direction == Direction.DOWN:
            self.head.y += 40

         # ---------- collisions & food ----------

        def collision_with_wall():
            return self.head in wall.segments

        def collision_with_self():
            return self.head in self.segments[:-1]

        def out_of_bounds():
            return (self.head.x < 0 or self.head.x >= 800 or
                    self.head.y < 0 or self.head.y >= 800)

        def game_over():
            return out_of_bounds() or collision_with_self() or collision_with_wall()

        if game_over():
            raise Exception("Game Over!")

        def detect_collision_with_food():
            return self.head.x == food.x and self.head.y == food.y

        def increase_the_size_of_snake_by_one():
            self.segments.append(Segment(food.x, food.y))

        def change_the_location_of_the_food():
            while True:
                food.x = random.randint(0, 19) * 40
                food.y = random.randint(0, 19) * 40
                seg = Segment(food.x, food.y)
                if seg not in self.segments and seg not in wall.segments:
                    break
            self.auto_pilot_path = []
            self.auto_pilot_visited = []

        if detect_collision_with_food():
            increase_the_size_of_snake_by_one()
            change_the_location_of_the_food()