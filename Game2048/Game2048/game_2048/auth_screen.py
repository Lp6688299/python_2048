import pygame
from .database import init_db, login, register

pygame.init()
FONT = pygame.font.SysFont("Arial", 26)
SMALL = pygame.font.SysFont("Arial", 20)

def draw_text(screen, text, pos, color=(255,255,255)):
    t = FONT.render(text, True, color)
    screen.blit(t, pos)

def draw_input_box(screen, label, text, rect, active):
    color = (0,200,0) if active else (200,200,200)
    pygame.draw.rect(screen, color, rect, 2)
    draw_text(screen, label, (rect.x, rect.y - 30))
    txt = FONT.render(text, True, (255,255,255))
    screen.blit(txt, (rect.x + 10, rect.y + 5))

def login_screen():
    init_db()
    screen = pygame.display.set_mode((400, 400))
    pygame.display.set_caption("Login / Register")

    username, password = "", ""
    active_box = None
    mode = "login"   # login / register
    msg = ""

    input_user = pygame.Rect(100, 120, 200, 40)
    input_pass = pygame.Rect(100, 180, 200, 40)
    btn_login = pygame.Rect(100, 250, 200, 40)
    btn_toggle = pygame.Rect(100, 310, 200, 40)

    running = True
    while running:
        screen.fill((40, 40, 40))
        draw_text(screen, "Game 2048 Login", (110, 50), (255, 255, 0))
        draw_input_box(screen, "Username", username, input_user, active_box=="user")
        draw_input_box(screen, "Password", "*"*len(password), input_pass, active_box=="pass")
        pygame.draw.rect(screen, (100,150,255), btn_login)
        pygame.draw.rect(screen, (150,100,255), btn_toggle)

        draw_text(screen, "Login" if mode=="login" else "Register", (170, 255))
        draw_text(screen, "Switch to Register" if mode=="login" else "Switch to Login", (115, 315), (230,230,230))
        draw_text(screen, msg, (100, 360), (255,100,100))

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                return None

            if event.type == pygame.MOUSEBUTTONDOWN:
                if input_user.collidepoint(event.pos):
                    active_box = "user"
                elif input_pass.collidepoint(event.pos):
                    active_box = "pass"
                elif btn_login.collidepoint(event.pos):
                    if username and password:
                        if mode == "login":
                            user = login(username, password)
                            if user:
                                return username  # ✅ Đăng nhập thành công
                            else:
                                msg = "Sai tài khoản hoặc mật khẩu!"
                        else:
                            ok = register(username, password)
                            msg = "Đăng ký thành công!" if ok else "Tên đã tồn tại!"
                elif btn_toggle.collidepoint(event.pos):
                    mode = "register" if mode=="login" else "login"
                    msg = ""

            if event.type == pygame.KEYDOWN:
                if active_box == "user":
                    if event.key == pygame.K_BACKSPACE:
                        username = username[:-1]
                    else:
                        username += event.unicode
                elif active_box == "pass":
                    if event.key == pygame.K_BACKSPACE:
                        password = password[:-1]
                    else:
                        password += event.unicode

        pygame.display.flip()
