# Snake

A classic Snake game built with Python and Pygame, featuring a colorful animated snake, a pink checkerboard grid, and a simple game interface.

## Preview

### Gameplay
![Snake Gameplay](images/snake.png)

### Game Over
![Game Over Screen](images/game-over.png)

## Features

- **Classic Snake gameplay:** Control the snake and collect food to increase your score.
- **Animated rainbow snake:** Each segment cycles through RGB colors, creating a rainbow effect.
- **Smooth movement:** Interpolated movement between grid positions.
- **Collision detection:** The game ends if the snake hits a wall or itself.
- **Win condition:** Fill the entire board to win.
- **Game timer:** Tracks how long each game lasts.
- **Score counter:** Displays the number of food items collected.
- **Animated end screen:** Displays a popup with the final result, score, and elapsed time.

## Requirements

- Python 3.10+
- Pygame

## Installation

1. Clone the repository:

   ```bash
   git clone https://github.com/pintomia06/snake.git
   ```

2. Navigate to the project folder:

   ```bash
   cd snake
   ```

3. Install Pygame:

   ```bash
   pip install pygame
   ```

## How to Play

1. Run the game:

   ```bash
   python snake.py
   ```

2. Press any key to start.
3. Use the arrow keys to control the snake.
4. Collect the food to grow and increase your score.
5. Avoid hitting the walls or your own body.
6. Try to fill the entire board to win!

## Controls

| Key | Action |
|---|---|
| ↑ | Move up |
| ↓ | Move down |
| ← | Move left |
| → | Move right |
| Any key | Start or return to the start screen |

## Game Rules

- The snake moves continuously in the current direction.
- Collecting food increases the snake's length and score.
- The snake cannot immediately reverse its direction.
- Hitting a wall or the snake's own body results in Game Over.
- Filling every cell on the board results in a victory.

## Project Structure

```text
snake/
├── snake.py
├── README.md
├── .gitignore
└── images/
    ├── snake.png
    └── game-over.png
```

## Customization

The game includes several adjustable settings:

- Window dimensions
- Grid size and cell dimensions
- Snake movement speed
- Background, grid, and border colors
- Snake animation colors

## Future Improvements

- Add sound effects and background music.
- Add difficulty levels.
- Include a high score system.
- Add a pause option.
- Add more visual themes.

## Technologies

- Python
- Pygame
