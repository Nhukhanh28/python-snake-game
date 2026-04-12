import pygame

RED = (232,20,22)
ORANGE = (255,165,0)
YELLOW = (250,235,54)
GREEN = (0, 255, 0)
LIGHT_BLUE = (72,125,231)
BLUE = (75,54,157)
PURPLE = (112,54,157)

class Snake():
    def __init__ (self, cell_size):
        self.cell_size = cell_size
        self.body = [[160, 160], [120, 160], [80, 160]] 
        self.palette = [RED, ORANGE, YELLOW, GREEN, LIGHT_BLUE, BLUE, PURPLE]

        self.colors = []
        for i in range(len(self.body)):
            color_index = i % len(self.palette)
            self.colors.append(self.palette[color_index])

        self.direction = "RIGHT" 
        self.next_direction = "RIGHT"
        self.length = 3


    def add_new_color(self):
        next_index = len(self.colors) % len(self.palette)
        self.colors.append(self.palette[next_index])
    
    def move(self):
        # Update the snake's direction replying on the moving 
        self.direction = self.next_direction
        head_x, head_y = self.body[0]

        if self.direction == "UP":
            head_y = head_y - self.cell_size
        
        if self.direction == "DOWN":
            head_y = head_y + self.cell_size

        if self.direction == "LEFT":
            head_x = head_x - self.cell_size

        if self.direction == "RIGHT":
            head_x = head_x + self.cell_size

        # Add a new entry to the first position in the list.
        new_head = [head_x, head_y]
        self.body.insert(0, new_head)

        # If the actual length is greater than the self.length variable (meaning it hasn't taken the bait), we remove the tail.
        if len(self.body) > self.length:
            self.body.pop()

    def draw_snake(self, screen, off_x, off_y):
        self.off_x = off_x
        self.off_y = off_y
        
        for i, segment in enumerate(self.body):
            color = self.colors[i % len(self.colors)]

            snake_rect = pygame.Rect(segment[0] + off_x, segment[1] + off_y, self.cell_size, self.cell_size)

            if i == 0:
                pygame.draw.rect(screen, color, snake_rect, border_radius = 5)
                self.draw_eyes(screen, segment)
            else:
                pygame.draw.rect(screen, color, snake_rect, border_radius = 5)

    def draw_eyes(self, screen, segment):
        # Customize eye position based on direction for a more natural look.
        pygame.draw.circle(screen, (255, 255, 255), (segment[0] + 12, segment[1] + 15), 6)
        pygame.draw.circle(screen, (255, 255, 255), (segment[0] + 28, segment[1] + 15), 6)

        pygame.draw.circle(screen, (0, 0, 0), (segment[0] + 12, segment[1] + 15), 3)
        pygame.draw.circle(screen, (0, 0, 0), (segment[0] + 28, segment[1] + 15), 3)

    def change_direction(self, new_direction):
        # Check the logic so that the snake cannot turn its head 180 degrees.
        if new_direction == "UP" and self.direction != "DOWN":
            self.next_direction = "UP"

        if new_direction == "DOWN" and self.direction != "UP":
            self.next_direction = "DOWN"

        if new_direction == "LEFT" and self.direction != "RIGHT":
            self.next_direction = "LEFT"

        if new_direction == "RIGHT" and self.direction != "LEFT":
            self.next_direction = "RIGHT"