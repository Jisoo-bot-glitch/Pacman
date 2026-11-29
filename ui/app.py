"""The window and the screen flow: menu, game, pause, end, menu"""

import logging

import pygame

from data.config import Config
from data.highscore import add_score, load_highscores, save_highscores
from game.actions import Action
from game.game import PLAYING, WON, Game
from game.maze_loader import MazeError
from ui.game_view import MARGIN, draw, window_size
from ui.hud import draw_hud
from ui.input import game_actions
from ui.screens.end_screen import SKIP, run_end_screen
from ui.screens.highscores import run_highscores
from ui.screens.instructions import run_instructions
from ui.screens.menu import (EXIT, HIGHSCORES, INSTRUCTIONS, PLAY,
                             run_menu)
from ui.screens.pause import MENU, RESUME, run_pause
from ui.sprites import load_font, load_sprites

logger = logging.getLogger(__name__)

FPS = 60
MAX_DT = 0.1
CHEAT_COLOR = (255, 80, 80)
TITLE = 'Chataigne Pacman'


class App:
    """Open the window and move between the screens

    Attributes:
        config: checked settings,
        window: the pygame window surface,
        clock: keeps 60 frames per second,
        sprites: all images,
        fonts: 'big', 'normal', 'small' for menus, 'hud', 'title' for HUD,
        scores: the top 10 highscores
    """

    def __init__(self, config: Config) -> None:
        """Start pygame, open the window, load images, fonts and scores

        Args:
            config: checked settings
        """
        self.config = config
        pygame.init()
        pygame.display.set_caption(TITLE)
        first = config.levels[0]
        empty_maze = [[0] * first.width for _ in range(first.height)]
        self.window = pygame.display.set_mode(window_size(empty_maze))
        self.clock = pygame.time.Clock()
        self.sprites = load_sprites()
        self.fonts = {
            'big': load_font(40),
            'normal': load_font(26),
            'small': load_font(18),
            'hud': load_font(18),
            'title': load_font(40),
        }
        self.scores = load_highscores(config.highscore_filename)

    def run(self) -> None:
        """Show the main menu and go where the player chooses, until Exit"""
        choice = ''
        while choice != EXIT:
            choice = run_menu(self.window, self.clock, self.fonts)
            if choice == PLAY:
                choice = self._play()
            elif choice == HIGHSCORES:
                choice = run_highscores(self.window, self.clock,
                                        self.fonts, self.scores)
            elif choice == INSTRUCTIONS:
                choice = run_instructions(self.window, self.clock,
                                          self.fonts)
        pygame.quit()

    def _resize(self, maze: list[list[int]]) -> None:
        """Make the window fit the maze of the new level

        Args:
            maze: the new maze
        """
        size = window_size(maze)
        if self.window.get_size() != size:
            self.window = pygame.display.set_mode(size)

    def _draw(self, game: Game) -> None:
        """Draw the maze, the HUD and CHEAT if a cheat was used

        Args:
            game: the running game
        """
        draw(self.window, game, self.sprites)
        draw_hud(self.window, game.session, self.fonts['hud'],
                 self.fonts['title'])
        if game.cheats.is_on():
            text = self.fonts['small'].render('CHEAT', True, CHEAT_COLOR)
            x = (self.window.get_width() - text.get_width()) // 2
            y = self.window.get_height() - MARGIN
            self.window.blit(text, (x, y))
        pygame.display.flip()

    def _play(self) -> str:
        """Play one game, then the end screen

        Returns:
            MENU to go back to the menu, EXIT if the window closes
        """
        try:
            game = Game(self.config)
        except MazeError as error:
            logger.error('cannot start the game: %s', error)
            return MENU
        level = game.session.level
        self._resize(game.maze)
        self.clock.tick(FPS)
        while game.state == PLAYING:
            dt = min(self.clock.tick(FPS) / 1000, MAX_DT)
            events = pygame.event.get()
            for event in events:
                if event.type == pygame.QUIT:
                    return EXIT
            for action in game_actions(events):
                if action == Action.PAUSE:
                    choice = run_pause(self.window, self.clock, self.fonts)
                    if choice != RESUME:
                        return choice
                    self.clock.tick(FPS)
                else:
                    game.handle_action(action)
            try:
                game.update(dt)
            except MazeError as error:
                logger.error('cannot make the next level: %s', error)
                return MENU
            if game.session.level != level:
                level = game.session.level
                self._resize(game.maze)
            self._draw(game)
        return self._end(game)

    def _end(self, game: Game) -> str:
        """Show the end screen and save the name in the highscores

        Args:
            game: the finished game

        Returns:
            MENU, or EXIT if the window closes
        """
        score = game.session.score
        name = run_end_screen(self.window, self.clock, self.fonts,
                              game.state == WON, score)
        if name is None:
            return EXIT
        if name != SKIP:
            self.scores = add_score(self.scores, name, score)
            save_highscores(self.config.highscore_filename, self.scores)
        return MENU
