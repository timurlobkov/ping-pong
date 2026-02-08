import pygame
import pygame_menu
pygame.init()


class GameSprite(pygame.sprite.Sprite):
    def __init__(self, player_image, player_x, player_y, player_speed, wight, height):
        self.image = pygame.transform.scale(pygame.image.load(player_image), (wight, height))
        self.speed = player_speed
        self.rect = self.image.get_rect()
        self.rect.x = player_x
        self.rect.y = player_y

    def reset(self):
        window.blit(self.image, (self.rect.x, self.rect.y))


class Player(GameSprite):
    def update_r(self):
        keys = pygame.key.get_pressed()
        if keys[pygame.K_UP] and self.rect.y > 5:
            self.rect.y -= self.speed
        if keys[pygame.K_DOWN] and self.rect.y < win_height - 150:
            self.rect.y += self.speed
    def update_l(self):
        keys = pygame.key.get_pressed()
        if keys[pygame.K_w] and self.rect.y > 5:
            self.rect.y -= self.speed
        if keys[pygame.K_s] and self.rect.y < win_height - 150:
            self.rect.y += self.speed


back = (200, 255, 255)
win_width = 600
win_height = 500
window = pygame.display.set_mode((win_width, win_height))
window.fill(back)
FPS = 60
clock = pygame.time.Clock()
pygame.font.init()


def main():
    font = pygame.font.SysFont('Arial', 36)
    score1 = 0
    score2 = 0
    max_score = 3
    finish = False
    font = pygame.font.Font(None, 35)
    lose1 = font.render('PLAYER 1 LOSE!', True, (180, 0, 0))
    lose2 = font.render('PLAYER 2 LOSE!', True, (180, 0, 0))
    speed_x = 3
    speed_y = 3
    racket1 = Player('platform.png', 30, 200,  4, 50, 150)
    racket2 = Player('platform.png', 520, 200, 4, 50, 150)
    ball = GameSprite('ball.png', 250, 250, 4, 50, 50)
    while True:
        for e in pygame.event.get():
            if e.type == pygame.QUIT:
                return


        if not finish:
            window.fill(back)
            racket1.update_l()
            racket2.update_r()
            ball.rect.x += speed_x
            ball.rect.y += speed_y

            if pygame.sprite.collide_rect(racket1, ball) or pygame.sprite.collide_rect(racket2, ball):
                speed_x  *= -1
                speed_y *= 1

            if ball.rect.y > win_height-50 or ball.rect.y < 0:
                speed_y *= -1
                

            if ball.rect.x > win_width - 50:
                score1 += 1
                ball.rect.x, ball.rect.y = 300, 250
                speed_x *= -1
            
            if ball.rect.x < 0:
                score2 += 1
                ball.rect.x, ball.rect.y = 300, 250
                speed_x *= -1

            if score1 >= max_score:
                finish = True
                win1_replay()

            if score2 >= max_score:
                finish = True
                win2_replay()


            racket1.reset()
            racket2.reset()
            ball.reset()

        
            score_1 = font.render('Player 1 :' + str(score1), 1, (255, 0, 0))
            window.blit(score_1, (10, 10))
            score_2 = font.render('Player 2 :' + str(score2), 1, (0, 0, 255))
            window.blit(score_2, (470, 10))



        pygame.display.update()
        clock.tick(FPS)


def start_menu():
    menu = pygame_menu.Menu('Пинг-понг', 600, 500, theme=pygame_menu.themes.THEME_BLUE)
    menu.add.button('START', main)
    menu.add.button('EXIT', pygame.quit)
    menu.mainloop(window)

def win1_replay():
    menu = pygame_menu.Menu('Пинг-понг', 600, 500, theme=pygame_menu.themes.THEME_BLUE)
    menu.add.label('PLAYER 1 WIN!')
    menu.add.button('Replay', main)
    menu.add.button('EXIT', quit)
    menu.mainloop(window)

def win2_replay():
    menu = pygame_menu.Menu('Пинг-понг', 600, 500, theme=pygame_menu.themes.THEME_BLUE)
    menu.add.label('PLAYER 2 WIN!') 
    menu.add.button('Replay', main)
    menu.add.button('EXIT', quit) 
    menu.mainloop(window)

start_menu()