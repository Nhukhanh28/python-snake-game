import pygame
import random
import os

class Food():
    def __init__ (self, cell_size, screen_width, screen_length, ui_height, red_img_path, golden_img_path):
        self.cell_size = cell_size
        self.screen_width = screen_width
        self.screen_length = screen_length
        self.ui_height = ui_height

        self.pos = [0, 0]
        self.type = "RED"

        self.red_raw = pygame.image.load(red_img_path)
        self.golden_raw = pygame.image.load(golden_img_path)

        self.red_img = pygame.transform.scale(self.red_raw, (cell_size, cell_size))
        self.golden_img = pygame.transform.scale(self.golden_raw, (cell_size, cell_size))

        self.reset_food([])

    def reset_food(self, forbidden_position):
        # Create a random location that doesn't overlap with the snake's body and choose the type of apple.
        while True:
            x = random.randint(0, (self.screen_width // self.cell_size) - 1) * self.cell_size
            y = random.randint(self.ui_height // self.cell_size, (self.screen_length // self.cell_size) - 1) * self.cell_size

            if [x, y] not in forbidden_position and (x, y) not in forbidden_position:
                self.pos = [x, y]
                break

        # The proportion of occurrence of the two types of apples.
        self.type = "GOLDEN" if random.random() < 0.15 else "RED"

    def draw_food(self, screen, off_x, off_y):
        self.off_x = off_x
        self.off_y = off_y

        if self.type == "GOLDEN":
            screen.blit(self.golden_img, (self.pos[0] + off_x, self.pos[1] + off_y))
        else:
            screen.blit(self.red_img, (self.pos[0] + off_x, self.pos[1] + off_y))