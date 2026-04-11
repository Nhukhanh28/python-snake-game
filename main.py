import pygame
from manager import *
from objects import *
from snake import *
from foods import *
from sounds_manager import *
from settings_menu import *

#------ CONSTANTS ------
SCREEN_WIDTH = 800
SCREEN_HEIGHT = 600
UI_HEIGHT = 120
CELL_SIZE = 40 

# Set up colors
GREEN = (118, 205, 38)
WHITE = (255, 255, 255)
BLUE = (50, 150, 255)
HOVER_BLUE = (100, 200, 255)
RED = (200, 0, 0)
HOVER_RED = (255, 50, 50)
GRAY = (100, 100, 100)
HOVER_GRAY = (150, 150, 150)

#------ INITIALIZATION ------
pygame.init()
pygame.mixer.init()
screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
pygame.display.set_caption("Rainbow Snake Game")
clock = pygame.time.Clock()

#------ GAME OBJECTS INITIALIZATION ------
save_manage = SaveManager()
level_manage = LevelManager()
sound = SoundManager()
game_ui = GameUI(SCREEN_WIDTH, UI_HEIGHT)
level_notification = LevelUp(SCREEN_WIDTH, SCREEN_HEIGHT)
game_over = GameOver(SCREEN_WIDTH, SCREEN_HEIGHT, "images\game_over.png")
shake_manager = ShakeScreen()
ui_manager = pygame_gui.UIManager((SCREEN_WIDTH, SCREEN_HEIGHT))
settings_ui = SettingsMenu(SCREEN_WIDTH, SCREEN_HEIGHT, ui_manager)

# Snake & Food 
snake = Snake(CELL_SIZE)
red_apple_path = "images/red_apple.png"
golden_apple_path = "images/golden_apple.png"
food = Food(CELL_SIZE, SCREEN_WIDTH, SCREEN_HEIGHT, UI_HEIGHT, red_apple_path, golden_apple_path)

# UI Elements
font_game = pygame.font.SysFont("monospace", 140, bold = True)
title_rainbow = RainbowText("RAINBOW", font_game, (60, 70))
title_snake = RainbowText("SNAKE", font_game, (60, 200))

start_button = Button("START", 150, 300, 180, 60, BLUE, HOVER_BLUE)
setting_button = Button("SETTINGS", 150, 400, 180, 60, BLUE, HOVER_BLUE)
exit_button = Button("EXIT", 150, 500, 180, 60, RED, HOVER_RED)
back_button = Button("BACK", 40, 520, 150, 50, GRAY, HOVER_GRAY)

star_img = "images\star_button.png"
slot_buttons = [
    StarButton("SLOT 1", 50, 90, 200, 200, star_img, 1),
    StarButton("SLOT 2", 300, 90, 200, 200, star_img, 2), 
    StarButton("SLOT 3", 180, 300, 200, 200, star_img, 3)
]

try:
    background_raw = pygame.image.load("images/menu_background.png")
    background_menu = pygame.transform.scale(background_raw, (SCREEN_WIDTH, SCREEN_HEIGHT))
except:
    background_menu = pygame.Surface((SCREEN_WIDTH, SCREEN_HEIGHT))
    background_menu.fill((30, 30, 30))
    print("Can not load the background image !")

#------ HELPER FUNCTIONS ------
# Draw grid
def draw_grid():
# Horizontal lines
    for x in range(UI_HEIGHT, SCREEN_HEIGHT + 1, CELL_SIZE):
        pygame.draw.line(screen, WHITE, (0, x), (SCREEN_WIDTH, x), 1)

# Vertical lines
    for y in range(0, SCREEN_WIDTH + 1, CELL_SIZE):
        pygame.draw.line(screen, WHITE, (y, UI_HEIGHT), (y, SCREEN_HEIGHT), 1)

pygame.draw.rect(screen, WHITE, (0, 0, SCREEN_WIDTH, SCREEN_HEIGHT), 2)

#------ STATE VARIATION ------
running = True
current_state = MENU 
snake_speed_delay = 0
current_slot = 1
current_level = 1 
current_score = 0   
red_apple_eaten = 0
is_paused = False

# Level Manager
level_data = level_manage.get_level_info(current_level)
obstacles = [tuple(p) for p in level_data.get("obstacles", [])]
mission_goal = level_data.get("mission_goal", 10)

#------ MAIN LOOP ------
while running:
    time_delta = clock.tick(60) / 1000 # Quan trọng: Cần thời gian delta cho UI

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

        ui_manager.process_events(event)

        if current_state == MENU:
            if start_button.button_clicked(event): current_state = SELECT_SLOT
            if setting_button.button_clicked(event): 
                current_state = SETTING
                settings_ui.show()
            if exit_button.button_clicked(event): running = False

        elif current_state == SELECT_SLOT:
            for i, button in enumerate(slot_buttons, 1):
                if button.is_clicked(event):
                    current_slot = i
                    data = save_manage.load_game(i)
                    current_score = data['Score'] if data else 0
                    current_level = data.get('Level', 1) if data else 1
                    level_data = level_manage.get_level_info(current_level)
                    obstacles = [tuple(p) for p in level_data.get("obstacles", [])]
                    mission_goal = level_data.get("mission_goal", 10)
                    level_notification.show(current_level)
                    current_state = PLAYING
                    sound.set_bgm_volume(True)

            if back_button.button_clicked(event): current_state = MENU

        elif current_state == SETTING:
            if event.type == pygame_gui.UI_BUTTON_PRESSED:
                if event.ui_element == settings_ui.back_button:
                    settings_ui.hide()
                    current_state = MENU
                elif event.ui_element == settings_ui.grid_button:
                    settings_ui.toggle_grid()
                elif event.ui_element == settings_ui.shake_button:
                    settings_ui.toggle_shake()

            if event.type == pygame_gui.UI_HORIZONTAL_SLIDER_MOVED:
                if event.ui_element == settings_ui.volume_slider:
                    sound.set_volume(event.value)

        elif current_state == PLAYING:
            if event.type == pygame.MOUSEBUTTONDOWN:
                if game_ui.pause_rect.collidepoint(event.pos):
                    is_paused = not is_paused 

            if event.type == pygame.KEYDOWN:
                directions = {
                    pygame.K_UP: "UP",
                    pygame.K_DOWN: "DOWN",
                    pygame.K_LEFT: "LEFT",
                    pygame.K_RIGHT: "RIGHT",

                    pygame.K_w: "UP",    
                    pygame.K_s: "DOWN",
                    pygame.K_a: "LEFT",
                    pygame.K_d: "RIGHT"
                }
                if event.key in directions:
                    snake.change_direction(directions[event.key])

                if is_paused and event.type == pygame.KEYDOWN:
                    if event.key == pygame.K_r: # R để Resume
                        is_paused = False
                    if event.key == pygame.K_q: # Q để Save & Quit
                        save_manage.save_game(current_slot, current_score, current_level)
                        snake = Snake(CELL_SIZE) 
                        current_state = MENU
                        is_paused = False
                        sound.set_bgm_volume(False)
        
        elif current_state == GAMEOVER:
            if game_over.retry_button.button_clicked(event):
                snake = Snake(CELL_SIZE)          
                current_score = 0              
                red_apple_eaten = 0            
                snake_speed_delay = 0            
                food.reset_food(snake.body + obstacles)
                game_over.reset_sound()
                sound.set_bgm_volume(True)
                current_state = PLAYING 
            elif game_over.home_button.button_clicked(event):
                snake = Snake(CELL_SIZE)          
                current_score = 0              
                red_apple_eaten = 0  
                game_over.reset_sound()
                current_state = MENU

    # LOGIC AND DRAWING 
    screen.blit(background_menu, (0, 0))

    if current_state == MENU:
        title_rainbow.update_and_draw(screen)
        title_snake.update_and_draw(screen)

        start_button.draw_button(screen)
        setting_button.draw_button(screen)
        exit_button.draw_button(screen)

    elif current_state == SELECT_SLOT:
        for buttons in slot_buttons: buttons .draw(screen, save_manage)
        back_button.draw_button(screen) 

    elif current_state == SETTING:
        ui_manager.update(time_delta)
        ui_manager.draw_ui(screen)

    elif current_state == PLAYING:
        shake_manager.shake_update() 
        off_x, off_y = (0, 0)

        if settings_ui.shake_enabled:
            off_x, off_y = shake_manager.get_offset()
         
        screen.fill(GREEN)

        if settings_ui.grid_enabled:
            draw_grid()

        # Draw Obstacles
        for pos in obstacles:
            pygame.draw.rect(screen, (139, 69, 19), (pos[0] + off_x, pos[1] + off_y, CELL_SIZE, CELL_SIZE))
            pygame.draw.rect(screen, (50, 50, 50), (pos[0], pos[1], CELL_SIZE, CELL_SIZE), 2)

        # Snake Movement Logic
        if not is_paused:
            if not level_notification.active:
                snake_speed_delay += 1
                if snake_speed_delay >= level_data.get("speed", 10):
                    snake.move()
                    snake_speed_delay = 0
                    head = snake.body[0]

                    # Collision & Progress
                    is_collision = (
                        (head[0] < 0 or head[0] >= SCREEN_WIDTH or 
                        head[1] < UI_HEIGHT or head[1] >=SCREEN_HEIGHT) or # Đâm tường
                        head in snake.body[1:] or # Tự cắn thân
                        tuple(head) in obstacles # Đâm vào vật cản
                    )

                    # Check Die
                    if is_collision:
                        current_state = GAMEOVER
                        game_over.play_sound()
                        save_manage.update_highscore(current_slot, current_score)
                        sound.set_bgm_volume(False)

                    # Check Eat Food
                    elif head == food.pos:
                        if food.type == "RED":
                            sound.play_eat()
                            current_score += 10
                            red_apple_eaten += 1
                            snake.length += 1
                            snake.add_new_color()

                        elif food.type == "GOLDEN": 
                            sound.play_golden()
                            current_score += 50 
                            snake.length += 2
                            snake_speed_delay -=3
                            snake.add_new_color()
                            snake.add_new_color()

                        food.reset_food(snake.body + obstacles)

            # Level Up Logic
            if red_apple_eaten >= mission_goal and current_level < 5:
                    current_level += 1
                    red_apple_eaten = 0 # Reset the apples

                    # Load the data from json 
                    level_data = level_manage.get_level_info(current_level)
                    obstacles = [tuple(p) for p in level_data.get("obstacles", [])]
                    mission_goal = level_data.get("mission_goal", 10)

                    snake = Snake(CELL_SIZE)
                    food.reset_food(snake.body + obstacles)
                        
                    sound.play_level_up()
                    shake_manager.start_shake(intensity = 8, duration = 15)    
                    level_notification.show(current_level)
            


        # Drawing Game Elements     
        snake.draw_snake(screen, off_x, off_y)
        food.draw_food(screen, off_x, off_y)
        progress = min(red_apple_eaten / mission_goal, 1)
        mission_msg = f"Eat {mission_goal} red apples ({red_apple_eaten}/{mission_goal})"
        game_ui.draw_ui(screen, current_score, mission_msg, progress)
        level_notification.update()
        level_notification.draw_level_up(screen, off_x, off_y)
        if is_paused:
            game_ui.draw_pause_menu(screen)

    elif current_state == GAMEOVER:
        data = save_manage.load_game(current_slot)
        high_score = data.get('Highscore', 0) if data else 0
        game_over.draw_gameover(screen, current_score, high_score)

    pygame.display.flip()
pygame.quit()