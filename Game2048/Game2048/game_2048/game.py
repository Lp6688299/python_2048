import pygame
from pygame.sprite import Group
import time
import base64
import os
import platform

from .settings import Settings
from .number import Number
from . import game_function as gf
from .scoreboard import Scoreboard
from .information import Information
from .button import Button
from .tips import Tips
from .database import update_score   # 🔥 thêm để lưu điểm người chơi


# noinspection PyBroadException
def read_inf():
    try:
        with open('inf.txt', mode='r') as local_inf:
            base64_inf = local_inf.read().encode()
            inf = eval(base64.decodebytes(base64_inf).decode())
    except:
        inf = {'bs': 0}
    return inf


def get_desktop():
    """Trả về đường dẫn thư mục lưu ảnh screenshot."""
    if platform.system().lower() == 'windows':
        import winreg
        key = winreg.OpenKey(
            winreg.HKEY_CURRENT_USER,
            r'Software\Microsoft\Windows\CurrentVersion\Explorer\Shell Folders'
        )
        desktop = winreg.QueryValueEx(key, "Desktop")[0] + r'\game_2048\screenshot'
    else:
        desktop = os.path.expanduser('~/Desktop/game_2048/screenshot')
    return desktop


def output():
    """In hướng dẫn chơi ra console."""
    if platform.system().lower() == 'windows':
        os.system('cls')
    print('\n\n' + '=' * 90)
    print('Some tips:')
    print(" - Use ⬅ ⬆ ➡ ⬇ or WASD keys to move the tiles.")
    print(" - Screenshot will be saved to ~/Desktop/game_2048/screenshot")
    print(" - You can’t make 4096 when there are already two 2048 blocks.")
    print(" - Reset and start a new challenge when stuck.")
    print('=' * 90 + '\n')


def run_game(username=None):
    """Hàm chính để chạy game (có thêm tham số username từ màn hình đăng nhập)."""

    current_path = os.path.dirname(__file__)
    os.chdir(current_path)

    desktop = get_desktop()
    if not os.path.exists(desktop):
        os.makedirs(desktop)

    output()

    pygame.init()
    screen = pygame.display.set_mode((400, 650))
    pygame.display.set_caption('2048')

    # --- Khởi tạo các đối tượng game ---
    settings = Settings()
    number = Number()
    button = Button(screen)
    blocks = Group()
    inf_read = read_inf()
    inf = Information()
    inf.best_score = inf_read.get('bs', 0)
    scoreboard = Scoreboard(screen, settings, inf)
    tips = Tips(screen)

    # --- Khởi tạo bàn cờ ---
    try:
        process = inf_read['process']
        inf.score = inf_read['ns']
        number.row_list = process[0]
        number.column_list = process[1]
        inf.game_finish = inf_read['finish']
        inf.game_over = inf_read['over']
        gf.creat_block(blocks, settings, screen, number)
    except KeyError:
        gf.random_create(number)
        gf.random_create(number)
        number.row_to_column()
        gf.creat_block(blocks, settings, screen, number)

    # --- Vòng lặp chính ---
    while True:
        gf.transition(blocks)
        gf.check_events(settings, screen, number, blocks, inf, scoreboard, button, desktop)
        gf.update_screen(settings, screen, blocks, scoreboard, button, inf, tips)

        # 🔥 Khi game over -> lưu điểm vào database
        if inf.game_over and username:
            update_score(username, inf.best_score)

        time.sleep(0.01)

