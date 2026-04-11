import pygame
import math
import os
import random
import colorsys

class Button():
    def __init__ (self, text, x, y, width, height, color, hover_color):
        self.text = text 
        self.rect = pygame.Rect(x, y, width, height)
        self.color = color
        self.hover_color = hover_color
        self.font = pygame.font.SysFont("Arial", 30, bold = True)

    def draw_button(self, screen):
        # Check if the mouse is pressing on the button
        mouse_hover = pygame.mouse.get_pos()
        if self.rect.collidepoint(mouse_hover):
            current_color = self.hover_color
        else:
            current_color = self.color
        
        # Draw the button
        pygame.draw.rect(screen, current_color, self.rect, border_radius = 12)

        # The button's text 
        text_surf = self.font.render(self.text, True, (255, 255, 255))
        text_rect = text_surf.get_rect(center = self.rect.center)
        screen.blit(text_surf, text_rect)

    def button_clicked(self, event):
        if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
            if self.rect.collidepoint(event.pos):
                return True
            return False
        
class RainbowText():
    def __init__ (self, text, font, base_pos):
        self.text = text
        self.font = font
        self.base_pos = base_pos # Tọa độ (x, y) gốc
        self.letter = list(text)
        self.outline_color = (255, 255, 255)
        self.outline_width = 10

    def update_and_draw(self, screen):
        current_time = pygame.time.get_ticks()
        x_offset = 0

        for i, char in enumerate(self.letter):
            # Tính toán màu cầu vồng (lệch pha i * 0.1)
            hue = (current_time * 0.001 + i * 0.05) % 1.0
            rgb = colorsys.hsv_to_rgb(hue, 0.8, 1.0)
            color = tuple(int(c * 255) for c in rgb)

            # Tính toán độ nảy (Sine wave)
            y_bounce = math.sin(current_time * 0.005 + i * 0.5) * 10 

            char_x = self.base_pos[0] + x_offset
            char_y = self.base_pos[1] + y_bounce

            outline_surf = self.font.render(char, True, self.outline_color)
            
            # Vẽ đè chữ trắng tại 4 vị trí lệch (trên, dưới, trái, phải)
            offsets = [(-self.outline_width, 0), (self.outline_width, 0), 
                       (0, -self.outline_width), (0, self.outline_width)]
            
            for ox, oy in offsets:
                outline_rect = outline_surf.get_rect(center=(char_x + ox, char_y + oy))
                screen.blit(outline_surf, outline_rect)

            # vẽ từng chữ cái
            char_surf = self.font.render(char, True, color)
            char_rect = char_surf.get_rect(center = (self.base_pos[0] + x_offset, self.base_pos[1] + y_bounce))

            screen.blit(char_surf, char_rect)

            # Tăng x_offset dựa trên độ rộng của chữ cái vừa vẽ
            x_offset += char_surf.get_width() + 15

class StarButton():
    def __init__(self, text, x, y, width, height, image_path, slot_id):
        self.slot_id = slot_id
        self.original_image = pygame.image.load(image_path).convert_alpha()
        self.image = pygame.transform.scale(self.original_image, (width, height))
        self.hover_image = pygame.transform.scale(self.original_image, (width + 10, height + 10))

        self.rect = self.image.get_rect(topleft = (x, y))

        self.font = pygame.font.SysFont("Arial", 25, bold = True)
        self.small_font = pygame.font.SysFont("Arial", 16)

        self.text_surf = self.font.render(text, True, (255, 255, 255))
        self.text_rect = self.text_surf.get_rect(center = self.rect.center)
        self.text = text

    def draw(self, screen, save_manager):
        mouse_pos = pygame.mouse.get_pos()
        is_hovering = self.rect.collidepoint(mouse_pos)

        if is_hovering:
            draw_pos = (self.rect.x - 5, self.rect.y - 5)
            display_img = self.hover_image
        else:
            draw_pos = self.rect.topleft
            display_img = self.image

        screen.blit(display_img, draw_pos)
        screen.blit(self.text_surf, self.text_rect)

        if is_hovering:
            self.draw_tooltip(screen, save_manager, mouse_pos)

    def is_clicked(self, event):
        if event.type == pygame.MOUSEBUTTONDOWN:
            if self.rect.collidepoint(event.pos):
                return True
            return False
        
    def draw_tooltip(self, screen, save_manager, mouse_pos):
        save_data = save_manager.load_game(self.slot_id)

        if save_data:
            content = [f"Status: Occupied", f"Score: {save_data['Score']}", f"Level: {save_data.get('Level', 1)}"]
        else:
            content = ["Status: Empty", "No data found"]

        padding = 10
        line_height = 20 
        width = 140
        height = len(content) * line_height + padding * 2

        tooltip_rect = pygame.Rect(mouse_pos[0] + 15, mouse_pos[1] + 15, width, height)
        pygame.draw.rect(screen, (40, 40, 40),  tooltip_rect, border_radius = 15)
        pygame.draw.rect(screen, (200, 200, 200), tooltip_rect, 1, border_radius = 15)

        for i, line in enumerate(content):
            text_surf = self.small_font.render(line, True, (255, 255, 255))
            screen.blit(text_surf, (tooltip_rect.x + padding, tooltip_rect.y + padding + i * line_height))

class GameUI():
    def __init__(self, screen_width, ui_height, font_path = None):
        self.screen_width = screen_width
        self.height = ui_height

        self.font = pygame.font.SysFont("Arial", 24, bold = True)
        self.small_font = pygame.font.SysFont("Arial", 18, bold = True)

        self.pause_rect = pygame.Rect(25, 25, 40, 40)

    def draw_ui(self, screen, score, mission_text, progress):
        margin = 10
        ui_rect = pygame.Rect(margin, margin, self.screen_width - (margin * 2), self.height - 20)
        
        overlay = pygame.Surface((ui_rect.width, ui_rect.height), pygame.SRCALPHA)
        pygame.draw.rect(overlay, (241, 175, 0, 200), (0, 0, ui_rect.width, ui_rect.height), border_radius = 15)
        screen.blit(overlay, (ui_rect.x, ui_rect.y))

        pygame.draw.rect(screen, (148, 83, 5, 100), ui_rect, width = 3, border_radius = 15)

        score_surf = self.font.render(f"SCORE: {score}", True, (255, 255, 255))
        score_rect = score_surf.get_rect(right = ui_rect.right - 20, centery = ui_rect.centery)
        screen.blit(score_surf, score_rect)

        pygame.draw.circle(screen, (148, 83, 5), self.pause_rect.center, 20)
        pygame.draw.rect(screen, (255, 255, 255), (self.pause_rect.x + 13, self.pause_rect.y + 10, 5, 20))
        pygame.draw.rect(screen, (255, 255, 255), (self.pause_rect.x + 23, self.pause_rect.y + 10, 5, 20))

        title_surf = self.small_font.render("- - - CURRENT MISSION - - -", True, (32, 90, 167))
        title_rect = title_surf.get_rect(center=(self.screen_width // 2, ui_rect.y + 20))
        screen.blit(title_surf, title_rect)

        text_surf = self.font.render(mission_text, True, (223, 0, 41))
        text_rect = text_surf.get_rect(center=(self.screen_width // 2, ui_rect.y + 45))
        screen.blit(text_surf, text_rect)

        bar_width = 360
        bar_height = 14
        bar_x = (self.screen_width - bar_width) // 2
        bar_y = ui_rect.y + 75

        pygame.draw.rect(screen, (60, 60, 60), (bar_x, bar_y, bar_width, bar_height), border_radius = 7)

        if progress > 0:
            current_bar_width = int(bar_width * min(progress, 1.0))
            # Vẽ phần nạp đầy
            pygame.draw.rect(screen, (0, 0, 238), (bar_x, bar_y, current_bar_width, bar_height), border_radius=7)
            # Thêm một đường highlight nhỏ phía trên thanh để tạo khối 3D
            pygame.draw.line(screen, (200, 255, 200), (bar_x + 5, bar_y + 3), (bar_x + current_bar_width - 5, bar_y + 3), 2)

    def draw_pause_menu(self, screen):
        pause_overlay = pygame.Surface(screen.get_size(), pygame.SRCALPHA)
        pause_overlay.fill((0, 0, 0, 150))
        screen.blit(pause_overlay, (0, 0))

        menu_width = 300
        menu_height = 250
        menu_rect = pygame.Rect((self.screen_width - menu_width) // 2, 
            (screen.get_height() - menu_height) // 2, 
            menu_width, menu_height
        )
        
        # Vẽ nền menu bo góc
        pygame.draw.rect(screen, (40, 40, 40), menu_rect, border_radius = 20)
        # Vẽ viền xanh cho menu trông "tech" hơn
        pygame.draw.rect(screen, (50, 150, 255), menu_rect, width = 3, border_radius = 20)

        # 3. Vẽ Tiêu đề "PAUSED"
        title_surf = self.font.render("GAME PAUSED", True, (255, 255, 255))
        title_rect = title_surf.get_rect(center=(menu_rect.centerx, menu_rect.y + 50))
        screen.blit(title_surf, title_rect)

        # 4. Vẽ hướng dẫn phím bấm
        # Resume
        resume_text = self.small_font.render("Press 'R' to Resume", True, (200, 200, 200))
        resume_rect = resume_text.get_rect(center=(menu_rect.centerx, menu_rect.y + 120))
        screen.blit(resume_text, resume_rect)

        # Save & Quit
        quit_text = self.small_font.render("Press 'Q' to Save & Quit", True, (255, 100, 100))
        quit_rect = quit_text.get_rect(center=(menu_rect.centerx, menu_rect.y + 170))
        screen.blit(quit_text, quit_rect)

class GameOver():
    def __init__ (self, screen_width, screen_height, image_path):
        self.raw_image = pygame.image.load(image_path).convert_alpha()
        self.title_image = pygame.transform.smoothscale(self.raw_image, (600, 200))
        self.title_rect = self.title_image.get_rect(center = (screen_width // 2, 150))

        self.font = pygame.font.SysFont("Arial", 50, bold = True)

        self.retry_button = Button("RETRY", screen_width // 2 - 100, 380, 200, 60, (50, 150, 255), (100, 200, 255))
        self.home_button = Button("HOME", screen_width // 2 - 100, 470, 200, 60, (100, 100, 100), (150, 150, 150))

        pygame.mixer.init()
        self.gameover_sound = pygame.mixer.Sound("sounds\game_over.wav")
        self.sound_played = False

    def play_sound(self):
        if not self.sound_played:
            self.gameover_sound.play()
            self.sound_played = True
    
    def reset_sound(self):
        self.sound_played = False

    def draw_gameover(self, screen, current_score, high_score):
        overlay = pygame.Surface(screen.get_size())
        overlay.set_alpha(180)
        overlay.fill((0, 0, 0))
        screen.blit(overlay, (0, 0))

        bounce_y = math.sin(pygame.time.get_ticks() * 0.005) * 10
        draw_rect = self.title_rect.copy()
        draw_rect.y += bounce_y
        screen.blit(self.title_image, draw_rect)

        # Score
        score_surf = self.font.render(f"SCORE: {current_score}", True, (255, 255, 255))
        score_rect = score_surf.get_rect(center=(screen.get_width() // 2, 300))
        screen.blit(score_surf, score_rect)

        # Best score
        high_surf = self.font.render(f"BEST: {high_score}", True, (255, 215, 0))
        high_rect = high_surf.get_rect(center=(screen.get_width() // 2, 340))
        screen.blit(high_surf, high_rect)

        self.retry_button.draw_button(screen)
        self.home_button.draw_button(screen)

class LevelUp():
    def __init__(self, screen_width, screen_height):
        self.screen_width = screen_width
        self.screen_height = screen_height

        self.overlay = pygame.Surface((screen_width, screen_height))
        self.overlay.fill((0, 0, 0))
        self.overlay.set_alpha(0)

        self.images = {i: pygame.image.load(f"images\levels\level_{i}.png").convert_alpha() for i in range (1, 6)}

        self.current_image = None
        self.alpha = 0
        self.active = False
        self.timer = 0

    def show(self, level_id):
        self.current_image = self.images.get(level_id)

        if self.current_image:
            self.alpha = 255
            self.active = True
            self.timer = 90

    def update(self):
        if self.active:
            if self.timer > 0:
                self.timer -= 1
                self.overlay.set_alpha(150)
                if self.timer < 20: # Bắt đầu mờ dần
                    self.alpha = max(0, self.alpha - 12)
                    self.overlay.set_alpha(max(0, self.overlay.get_alpha() - 10))
            else:
                self.active = False

    def draw_level_up(self, screen, off_x, off_y):
        self.off_x = off_x
        self.off_y = off_y
        
        if self.active:
            screen.blit(self.overlay, (0, 0))
            if self.current_image:
                draw_surf = self.current_image.copy() #Create a copy of the image
                draw_surf.set_alpha(self.alpha)

                draw_rect = draw_surf.get_rect(center = (self.screen_width // 2, 360))
                screen.blit(draw_surf, draw_rect)

class ShakeScreen():
    def __init__(self):
        self.intensity = 0
        self.duration = 0
        self.offset_x = 0
        self.offset_y = 0

    def start_shake(self, intensity = 8, duration = 15):
        # intensity = Độ mạnh của cú rung (pixel)
        # duration = Thời gian rung (số khung hình - frames)
        self.intensity = intensity
        self.duration = duration
    
    def shake_update(self):
        if self.duration > 0:
            # Tạo độ lệch ngẫu nhiên trong khoảng [-intensity, intensity]
            self.offset_x = random.randint(-self.intensity, self.intensity)
            self.offset_y = random.randint(-self.intensity, self.intensity)
            self.duration -= 1
        else:
            # Hết thời gian rung thì đưa màn hình về vị trí cũ
            self.offset_x = 0
            self.offset_y = 0

    def get_offset(self):
        return self.offset_x, self.offset_y