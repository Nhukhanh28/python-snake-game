import pygame

class SoundManager:
    def __init__(self):
        pygame.mixer.init()
        self.eat_sound = pygame.mixer.Sound("sounds\eat_red_apple.wav")
        self.golden_eat_sound = pygame.mixer.Sound("sounds\eat_golden_apple.wav")
        self.level_up_sound = pygame.mixer.Sound("sounds\level_up.wav")

        self.main_theme = pygame.mixer.music.load("sounds\main_them.mp3")
        self.main_theme = pygame.mixer.music.play(-1)
        self.main_theme = pygame.mixer.music.set_volume(0.6)

        self.set_volume(0.5)

    def set_volume(self, volume):
        self.current_volume = volume
        pygame.mixer.music.set_volume(volume)
        self.eat_sound.set_volume(volume)
        self.level_up_sound.set_volume(min(volume + 0.2, 1.0))
        self.golden_eat_sound.set_volume(min(volume + 0.1, 1.0))
                                         
    def set_bgm_volume(self, is_playing):
        if is_playing:
            pygame.mixer.music.set_volume(self.current_volume * 0.3)
        else:
            pygame.mixer.music.set_volume(self.current_volume)  

    def play_eat(self): self.eat_sound.play()

    def play_golden(self): self.golden_eat_sound.play()

    def play_level_up(self): self.level_up_sound.play()
