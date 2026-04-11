import json
import os 

MENU = "MENU"
PLAYING = "PLAYING"
SETTING = "SETTING"
GAMEOVER = "GAMEOVER"
SELECT_SLOT = "SELECT_SLOT"

# Starting from the menu screen
current_state = MENU

class SaveManager():
    def __init__(self):
        if not os.path.exists("saves"):
            os.makedirs("saves")

    def get_save_path(self, slot_id):
        return f"saves/slot_{slot_id}.json"
    
    def save_game(self, slot_id, score, level):
        old_data = self.load_game(slot_id)
        highscore = old_data.get('Highscore', 0) if old_data else 0

        if score > highscore:
            highscore = score

        data = {
            'Score' : score,
            'Level' : level,
            'Highscore': highscore,
            'Status' : "Occupied"
        }

        try:
            with open(self.get_save_path(slot_id), "w") as saving_file:
                json.dump(data, saving_file, indent = 4)
        except Exception as e:
            print(f"Error saving game: {e}")


    def load_game(self, slot_id):
        path = self.get_save_path(slot_id)
        if os.path.exists(path):
            try:
                with open(path, "r") as loading_file:
                    return json.load(loading_file)
            except Exception as e:
                print(f"Error loading game: {e}")
        return None
    
    def check_slot_status(self, slot_id):
        return os.path.exists(self.get_save_path(slot_id))
    
    def update_highscore(self, slot_id, current_score):
        data = self.load_game(slot_id)

        if data:
            old_highscore = data.get('Highscore', 0)
            if current_score > old_highscore:
                data['Highscore'] = current_score
                self.save_game_full(slot_id, data)
                return True
        return False
    
    def save_game_full(self, slot_id, data):
        try:
            with open(self.get_save_path(slot_id), "w") as saving_file:
                json.dump(data, saving_file, indent = 4)
        except Exception as e:
            print(f"Error saving game: {e}")

    
class LevelManager():
    def __init__(self, file_path = "levels\levels.json"):
        with open(file_path, "r") as level_file:
            self.data = json.load(level_file)

    def get_level_info(self, level_id):
        return self.data.get(str(level_id), {})
    
