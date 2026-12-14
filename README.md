# Rainbow Snake Game

A colorful Snake game built with Python and Pygame. Players complete missions across five levels, avoid obstacles, collect two types of apples, and save their progress in three game slots.

## Features

- Arrow-key and WASD controls
- Red apples worth 10 points
- Golden apples worth 50 points
- Five increasingly difficult levels
- Obstacles in the later levels
- Three save slots
- Current score, high score, level, and mission progress
- Pause, resume, save, and quit controls
- Adjustable volume
- Optional grid display
- Optional screen shake
- Rainbow menu title and level animations
- Sound effects and background music

## Requirements

- Python 3.10 or newer
- Pygame
- pygame_gui

## Installation

Clone the repository:

```bash
git clone https://github.com/Nhukhanh28/python-snake-game.git
cd python-snake-game
```

Install the dependencies:

```bash
pip install pygame pygame_gui
```

## Running the Game

Run the game from the project root:

```bash
python main.py
```

Run the command from the project directory because the game uses relative paths for images, sounds, level data, and save files.

## How to Play

1. Select **START** from the menu.
2. Choose one of the three save slots.
3. Move the snake and eat apples.
4. Eat the required number of red apples to advance to the next level.
5. Avoid walls, your own body, and obstacles.

### Controls

| Key | Action |
|---|---|
| `Up Arrow` or `W` | Move up |
| `Down Arrow` or `S` | Move down |
| `Left Arrow` or `A` | Move left |
| `Right Arrow` or `D` | Move right |
| Pause button | Pause or resume |
| `R` | Resume while paused |
| `Q` | Save and return to the menu while paused |

## Apples

| Apple | Points | Effect |
|---|---:|---|
| Red apple | 10 | Adds to mission progress and increases snake length |
| Golden apple | 50 | Increases snake length twice and slightly increases speed |

Golden apples have a 15% chance of appearing at each new food location.

## Levels

Level settings are stored in `levels/levels.json`.

| Level | Red apples required | Obstacles |
|---:|---:|---|
| 1 | 10 | None |
| 2 | 15 | Vertical obstacle groups |
| 3 | 20 | Complex obstacle layout |
| 4 | 25 | Dense obstacle layout |
| 5 | 30 | Final obstacle layout |

Every level is faster than the previous one. Completing a level resets the snake and mission counter, loads the next obstacle layout, and displays a level-up animation.

## Game Settings

Open **SETTINGS** from the main menu to configure:

- Master volume
- Grid display
- Screen shake

## Saving

Progress is stored in JSON files inside the `saves/` directory:

- `saves/slot_1.json`
- `saves/slot_2.json`
- `saves/slot_3.json`

Each save file contains:

- Current score
- Current level
- High score
- Slot status

Press `Q` while paused to save the current score and level and return to the main menu. The high score is also updated when the player loses.

## Project Structure

```text
python-snake-game/
├── main.py
├── manager.py
├── objects.py
├── snake.py
├── foods.py
├── settings_menu.py
├── sounds_manager.py
├── levels/
│   └── levels.json
├── images/
├── sounds/
└── saves/
```

| File | Purpose |
|---|---|
| `main.py` | Main game loop, game states, collision detection, and drawing |
| `snake.py` | Snake movement, direction, colors, and rendering |
| `foods.py` | Random apple placement and rendering |
| `manager.py` | Level configuration and save management |
| `objects.py` | Buttons, UI, game-over screen, and screen effects |
| `settings_menu.py` | Volume, grid, and screen-shake settings |
| `sounds_manager.py` | Background music and sound effects |

## Assets

The game uses PNG images for menus, level notifications, apples, and the game-over screen. WAV and MP3 files are used for sound effects and background music.

```text
images/
sounds/
```

## Troubleshooting

### Pygame is not installed

```bash
pip install pygame
```

### pygame_gui is not installed

```bash
pip install pygame_gui
```

### Images or sounds are missing

Make sure the `images/` and `sounds/` directories exist and run `python main.py` from the project root.

## Author

Nhukhanh28