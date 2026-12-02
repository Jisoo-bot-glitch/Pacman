# Decisions

Main choices we made, why, and who decided.
Most of them come from our day-1 meeting (Nov 10–11). Later changes are dated.

## Technology

| Date | Decision | Why | Who |
|---|---|---|---|
| Nov 11 | Use **pygame-ce** instead of pygame (code still uses `import pygame`) | pygame does not install on Python 3.14 (no prebuilt package, it needs SDL to compile). pygame-ce installs on Mac and on school Linux | Jisoo proposed, both agreed |
| Nov 11 | Only use pygame features that have an MLX equivalent: window, images, rectangles, text, keyboard, clock. No rotate, no scale, no sound | Subject chapter 4 |  -  |
| Nov 11 | One sprite per direction instead of rotating images | Rotation is not allowed (see above) |  -  |

## Game rules

| Date | Decision | Why | Who |
|---|---|---|---|
| Nov 11 | Tile-based movement (positions are always cells), 60 FPS | Simple and easy to test. Smooth drawing can be added later only in `game_view.py` | Both |
| Nov 11 | Pacgums on every walkable cell except the start, super-pacgums in the 4 corners | Classic Pac-Man layout | Both |
| Nov 11 | Our code uses its own `random.Random()` | The assigned package calls `random.seed()` on Python's shared random | Both |
| Nov 16 | Ghosts chase with BFS (shortest path). `next_step(maze, start, target)` returns only the next cell, and takes any target cell | Subject 6.3 lets us choose the chase behavior. Only one step, because the player keeps moving. Any target, so eaten ghosts can go back to their corner and personalities can be added later | Jisoo |
| Nov 16 | BFS queue is a `deque`, visited cells a `set`, arrows a `dict` | `popleft()` is fast, "already visited?" is fast, and arrows are pairs (cell → cell that found it) | Jisoo |
| Nov 17 | Ghost speed 0 or less = the ghost does not move (and its timer does not fill up) | No ZeroDivisionError, and no sudden jump after the freeze cheat ends | Elvira asked, Jisoo |
| Nov 20 | Ghost states: CHASE → FRIGHTENED (rabbit eats a carrot) → EATEN (rabbit eats the ghost) → CHASE. Another carrot restarts the frightened timer | One state at a time, each with its own timer. Easy to test | Jisoo |
| Nov 20 | An eaten ghost disappears, then comes back at its spawn corner after `respawn_time` | Simpler than drawing eyes walking home, same effect in the game | Jisoo |
| Nov 21 | Frightened ghosts run away: find the BFS step toward the rabbit, then choose randomly among the other open cells. In a dead end, take that step anyway | Uses the BFS we already have, and stays simple | Jisoo |
| Nov 24 | Ghost personalities are a bonus, only if we have time at the end | Subject 6.3 lets us choose the chase behavior. Personalities are only in the Foreword | Jisoo proposed, Elvira agreed |
| Nov 29 | Only one cheat mode at a time (1 invincible, 3 freeze, 5 speed). Another key switches the mode, the same key turns it off. 2 (skip level) and 4 (extra life) are done once | With several cheats on, we could not tell which one was working. The evaluator must test each feature easily (6.5) | Jisoo proposed, Elvira implemented |
| Nov 30 | `config.json` lists every key with comments, and 10 levels from small (15 × 11) to big (30 × 20). Slower cats: ghosts 2, frightened ghosts 1 cell/s. The defaults in the code do not change | The evaluator sees every value they can change. Bigger mazes make the later levels harder, and slower cats keep the first levels easy | Jisoo |


## Display

| Date | Decision | Why | Who |
|---|---|---|---|
| Nov 11 | Tile size **32 → 36 px** | Tested on screen before drawing sprites: 32 px looked too small | Jisoo tested, both agreed |
| Nov 11 | 20 px margin around the maze | Thick wall lines were cut at the window edge | Jisoo found it, explained to Elvira |
| Nov 13 | HUD height **40 → 48 px**, HUD font 28 | 40 px looked too small for the text and the lives icons | Jisoo proposed, Elvira agreed |
| Nov 13 | `TILE_SIZE`, `MARGIN`, `HUD_HEIGHT` live together in `ui/game_view.py` | The window size depends on all three; Elvira's HUD imports `HUD_HEIGHT` | Both |
| Nov 12 | Our own theme instead of the original Pac-Man: the player is a rabbit, pacgums are leaves, super-pacgums are carrots, ghosts are cats | Avoid copyrighted sprites, and make the game our own | Decided together, sprites drawn by Jisoo |
| Nov 13 | Two fish stickers on fixed blocks of the "42" pattern | Decoration only. Fixed blocks (counted in drawing order) so they stay on the "42" for every maze size and never flicker | Jisoo |
| Nov 16 | Drawing order: maze → pacgums → ghosts → player (player on top) | The player must always see their own character, also with the invincibility cheat | Jisoo |
| Nov 17 | Keep `pygame.draw.line` / `rect` for walls and the "42" | Students who passed confirmed it was accepted. Plan B: draw walls as small images with `blit` | Both |
| Nov 17 | A missing or broken sprite becomes a pink square, with a warning on stderr | Subject: "Robust error handling, no crash!" | Elvira asked, Jisoo |
| Nov 20 | Frightened ghosts blink (blue / white every 250 ms) in the last 2 seconds | Tells the player that the cats will chase again soon | Jisoo |
| Nov 27 | HUD on top: score and lives, then level and time, title on the right. The maze moves down by `HUD_HEIGHT` | Subject 6.8: the HUD is always visible. Only `cell_to_pixel` changed, because every drawing function uses it | Jisoo |
| Nov 27 | Outside the maze is navy blue, inside stays white | The yellow title is not visible on white | Jisoo |
| Nov 29 | The cheat mode name is shown under the title, not at the bottom of the window | On a Mac the bottom of the window was hidden by the Dock | Jisoo proposed, Elvira agreed |
| Nov 29 | The title uses the small font when the window is too narrow | With 15 columns the big title covered Level and Time | Elvira found it, Jisoo fixed it |
| Nov 29 | Small leaves, like the dots in Pac-Man | Big leaves on every cell hid the rabbit and the cats | Elvira asked, Jisoo drew them |
| Nov 29 | Two rabbit pictures next to the menu options, made at their final size (72 and 108 px) | No scaling in the game (MLX rule). Checked with the smallest window (580 × 484) | Jisoo |


## Team workflow

| Date | Decision | Why | Who |
|---|---|---|---|
| Nov 11 | One owner per file, no shared `entities.py` (player data in `player.py`, ghost data in `ghost.py`) | Avoid merge conflicts | Both |
| Nov 11 | One branch each, PRs merged only after the other one reviews them, `main` protected | Every line is seen by both of us | Both |
| Nov 11 | Work with fake data until the other part is ready | We can work in parallel without waiting | Both |
| Nov 13 | `try_view.py`: temporary demo that draws the game with fake data | Lets us see the screen before `app.py` exists, and shows how `app.py` can call `game_view` | Jisoo |
| Nov 14 | Jisoo creates `docs/project_management/` first, each of us then fills in our own sections | Avoid both creating the same files | Jisoo |
| Nov 16 | `Position` type moved to `game/grid.py` | `game/` must not import from `ui/`, so the game logic can be tested without pygame | Jisoo |
| Nov 17 | `game_view.draw(screen, game, sprites)` is the only drawing call for app.py. What `game` must have is written as a `GameView` Protocol in `game_view.py` | One door into the drawing code, and mypy checks that Game has the right names | Elvira asked, Jisoo |
| Nov 21 | `try_view.py` has fake rules: arrow keys move the rabbit, F frightens the cats, E eats them, simple same-cell collision | Test the ghost features before `game.py` exists. The real rules will be in Elvira's `game.py` | Jisoo |
| Nov 29 | `try_view.py` removed | The real app works, so the demo is not needed anymore | Elvira asked, Jisoo |
| Nov 29 | `highscores.json` is not in git | It changes every time we play, and the evaluation should start with no scores. The game starts with an empty list when the file is missing | Jisoo proposed |
| Dec 1 | Base class `Mover` (`game/mover.py`): `pos`, `direction`, `speed`, `can_go()` (the wall rule) and `step()`. `Player` and `Ghost` inherit from it | Evaluation question 21: the "do not cross walls" rule must be inherited by the player and the ghosts. Before, both called the same function `can_move()` | Jisoo found it, Elvira did Mover and Player, Jisoo did Ghost |
