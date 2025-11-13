from .auth_screen import login_screen
from .game import run_game
from .database import init_db
init_db()

def main():
    username = login_screen()
    if username:
        print(f"Xin chào, {username}!")
        run_game(username)

if __name__ == "__main__":
    main()
