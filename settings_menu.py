import pygame 
import pygame_gui
from pygame_gui.elements import UIHorizontalSlider, UIButton, UILabel, UIPanel

class SettingsMenu():
    def __init__ (self, screen_width, screen_height, manager):
        self.manager = manager

        self.shake_enabled = True  # Vibration is enabled by default
        self.grid_enabled = False

        # Create a container
        panel_width = 300  
        panel_height = 450
        center_x = (screen_width - panel_width) // 2
        center_y = (screen_height - panel_height) // 2
        self.panel_rect = pygame.Rect((center_x, center_y), (panel_width, panel_height))
        self.container_panel = UIPanel(relative_rect = self.panel_rect, manager = self.manager, starting_height = 1)

        # Volume Slider 
        self.volume_label = UILabel(
            relative_rect = pygame.Rect((0, 50), (self.container_panel.relative_rect.width, 30)),
            text = "Volume",
            manager = self.manager, 
            container = self.container_panel
        )
        
        self.volume_slider = UIHorizontalSlider(
            relative_rect = pygame.Rect((50, 90), (self.container_panel.relative_rect.width - 100, 30)),
            start_value = 0.5, 
            value_range = (0.0, 1.0), 
            manager = self.manager, 
            container = self.container_panel
        )
        
        # Grid on / off button
        self.grid_button = UIButton(
            relative_rect=pygame.Rect((50, 150), (self.container_panel.relative_rect.width - 100, 40)),
            text = "Toggle Grid: OFF", 
            manager = self.manager, 
            container = self.container_panel
        )
        
        # Screen Vibration On/Off Button
        self.shake_button = UIButton(
            relative_rect=pygame.Rect((50, 210), (self.container_panel.relative_rect.width - 100, 40)),
            text = "Screen Shake: ON", 
            manager = self.manager, 
            container = self.container_panel
        )

        # Back Button
        self.back_button = UIButton(
            relative_rect = pygame.Rect((50, 350), (self.container_panel.relative_rect.width - 100, 40)), 
            text = "Back to Menu",
            manager = self.manager, 
            container = self.container_panel
        )

        self.hide()

    def toggle_shake(self):
        self.shake_enabled = not self.shake_enabled
        new_text = f"Screen Shake: {'ON' if self.shake_enabled else 'OFF'}"
        self.shake_button.set_text(new_text)

    def toggle_grid(self):
        self.grid_enabled = not self.grid_enabled
        new_text = f"Toggle Grid: {'ON' if self.grid_enabled else 'OFF'}"
        self.grid_button.set_text(new_text)

    def show(self):
        self.container_panel.show()

    def hide(self):
        self.container_panel.hide()
