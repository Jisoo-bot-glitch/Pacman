"""Shared helpers for the menu screens: colors, text and a choice list"""

import pygame

BACKGROUND = (25, 35, 80)
TEXT = (255, 255, 255)
TITLE = (255, 215, 0)
SELECTED = (255, 140, 0)
HINT = (170, 180, 210)
FPS = 30
PICTURE_GAP = 10

QUIT = -1
BACK = -2

Fonts = dict[str, pygame.font.Font]


def draw_center(screen: pygame.Surface, font: pygame.font.Font,
                text: str, y: int, color: tuple[int, int, int]) -> None:
    """Draw one line of text centered on x

    Args:
        screen: the window surface,
        font: font to use,
        text: the text,
        y: top of the text in pixels,
        color: RGB color
    """
    image = font.render(text, True, color)
    x = (screen.get_width() - image.get_width()) // 2
    screen.blit(image, (x, y))


def draw_lines(screen: pygame.Surface, font: pygame.font.Font,
               lines: list[str], y: int) -> None:
    """Draw several lines centered, one under the other

    Args:
        screen: the window surface,
        font: font to use,
        lines: the lines of text,
        y: top of the first line in pixels
    """
    step = font.get_linesize()
    for line in lines:
        draw_center(screen, font, line, y, TEXT)
        y += step


def is_enter(event: pygame.event.Event) -> bool:
    """Check if the event is Enter (main keyboard or keypad)

    Args:
        event: one pygame event

    Returns:
        True for a press on Enter
    """
    return (event.type == pygame.KEYDOWN
            and event.key in (pygame.K_RETURN, pygame.K_KP_ENTER))


def choose(window: pygame.Surface, clock: pygame.time.Clock,
           fonts: Fonts, title: str, options: list[str],
           background: pygame.Surface | None = None,
           left_picture: pygame.Surface | None = None,
           right_picture: pygame.Surface | None = None) -> int:
    """Show a list of options, the player picks one with arrows + Enter

    Args:
        window: the window surface,
        clock: clock to limit the frame rate,
        fonts: loaded fonts ('big', 'normal', 'small'),
        title: big text on top,
        options: text of each option,
        background: image drawn behind (the paused game), or None,
        left_picture: image left of the options (menu only), or None,
        right_picture: image right of the options (menu only), or None

    Returns:
        index of the option, BACK for Escape, QUIT if the window closes
    """
    selected = 0
    while True:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return QUIT
            if is_enter(event):
                return selected
            if event.type != pygame.KEYDOWN:
                continue
            if event.key in (pygame.K_UP, pygame.K_w):
                selected = (selected - 1) % len(options)
            elif event.key in (pygame.K_DOWN, pygame.K_s):
                selected = (selected + 1) % len(options)
            elif event.key == pygame.K_ESCAPE:
                return BACK
        if background is None:
            window.fill(BACKGROUND)
        else:
            window.blit(background, (0, 0))
        top = window.get_height() // 4
        draw_center(window, fonts['big'], title, top, TITLE)
        y = top + fonts['big'].get_linesize() + 30
        option_ys = []
        for i in range(len(options)):
            option_ys.append(y)
            color = TEXT
            text = options[i]
            if i == selected:
                color = SELECTED
                text = '> ' + text + ' <'
            draw_center(window, fonts['normal'], text, y, color)
            y += fonts['normal'].get_linesize() + 10
        width = window.get_width()
        if right_picture is not None:
            exit_right = (width + fonts['normal'].size(options[-1])[0]) // 2
            middle = (exit_right + width) // 2
            x = middle - right_picture.get_width() // 2
            window.blit(right_picture, (x, option_ys[-1]))
        if left_picture is not None:
            widest = 0
            for option in options:
                w = fonts['normal'].size('> ' + option + ' <')[0]
                if w > widest:
                    widest = w
            x = (width - widest) // 2 - PICTURE_GAP - left_picture.get_width()
            bottom = option_ys[-1] + fonts['normal'].get_linesize()
            center = (option_ys[-2] + bottom) // 2
            window.blit(left_picture,
                        (x, center - left_picture.get_height() // 2))
        draw_center(window, fonts['small'], 'arrows + Enter',
                    window.get_height() - 40, HINT)
        pygame.display.flip()
        clock.tick(FPS)


def wait_back(window: pygame.Surface, clock: pygame.time.Clock,
              fonts: Fonts, title: str, lines: list[str]) -> int:
    """Show a title and some text until Enter or Escape

    Args:
        window: the window surface,
        clock: clock to limit the frame rate,
        fonts: loaded fonts ('big', 'normal', 'small'),
        title: big text on top,
        lines: text under the title

    Returns:
        BACK when the player leaves, QUIT if the window closes
    """
    while True:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return QUIT
            if is_enter(event):
                return BACK
            if event.type == pygame.KEYDOWN and event.key == pygame.K_ESCAPE:
                return BACK
        window.fill(BACKGROUND)
        draw_center(window, fonts['big'], title, 20, TITLE)
        draw_lines(window, fonts['small'], lines,
                   30 + fonts['big'].get_linesize())
        draw_center(window, fonts['small'], 'Enter or Esc to go back',
                    window.get_height() - 30, HINT)
        pygame.display.flip()
        clock.tick(FPS)
