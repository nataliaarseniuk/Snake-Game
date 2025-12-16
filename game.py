import pygame
from direction import Direction
from food import Food
from snake import Snake
from segment import Segment
from wall import Wall

class Game:
    def __init__(self):
        pygame.init()

        self.SCREEN_WIDTH_AND_HEIGHT = 800
        self.SCREEN_SIZE = 800
        self.BLOCK_SIZE = 40  
        self.snake = Snake()
        self.food = Food()
        self.wall = Wall()

    def run(self):  

        # game window
        self.screen = pygame.display.set_mode((800,800))
        pygame.display.set_caption("Snake Game 🐍")
    
        running = True
        clock = pygame.time.Clock()
        pause = False

        while running: 
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    running = False
                elif event.type == pygame.KEYDOWN:
                    if event.key == pygame.K_UP and not pause:
                        self.snake.direction = Direction.UP 
                    elif event.key == pygame.K_DOWN and not pause:
                        self.snake.direction = Direction.DOWN
                    elif event.key == pygame.K_LEFT and not pause:
                        self.snake.direction = Direction.LEFT 
                    elif event.key == pygame.K_RIGHT and not pause:
                        self.snake.direction = Direction.RIGHT 
                    elif event.key == pygame.K_a and not pause:
                        self.snake.auto_pilot = True
                    elif event.key == pygame.K_SPACE:
                        pause = False
                        self.snake = Snake()
                        # walls are generated in random places every game
                        self.wall = Wall()

            try:
                if not pause:
                    self.snake.update(self.food, self.wall)
                    self.draw()
            except Exception:
                self.display_game_over()
                pause = True


            clock.tick(10)


    def draw(self):
        self.screen.fill((255, 255, 255)) 
        # for debugging
        # # draw grid lines
        # for i in range(0, self.SCREEN_WIDTH_AND_HEIGHT, self.BLOCK_SIZE):
        #     pygame.draw.line(self.screen, (0, 0, 0), (i, 0), (i, self.SCREEN_WIDTH_AND_HEIGHT))
        #     pygame.draw.line(self.screen, (0, 0, 0), (0, i), (self.SCREEN_WIDTH_AND_HEIGHT, i))

        self.snake.draw(self.screen)
        self.food.draw(self.screen)
        self.wall.draw(self.screen)

        font = pygame.font.Font("freesansbold.ttf", 32)
        text = font.render(
            f"Score: {len(self.snake.segments) - 3}", True, (0, 0, 0), (255, 255, 255)
        )
        textRect = text.get_rect()
        textRect.center = (self.SCREEN_SIZE // 2, 40)
        self.screen.blit(text, textRect)

        pygame.display.flip()
    
        
    def display_game_over(self):
        self.screen.fill((255, 255, 255)) 
        font = pygame.font.SysFont("Arial", 36)
        text = font.render("Game Over. Hit space to restart!", True, (0,0,0))
        self.screen.blit(text, (400 - text.get_width()/2, 400 - text.get_height()/2))
        pygame.display.flip()

