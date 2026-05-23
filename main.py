import pygame

pygame.init()

WIDTH, HEIGHT = 600, 400
screen = pygame.display.set_mode((WIDTH, HEIGHT))
font = pygame.font.SysFont(None, 40)


class Button:
    def __init__(self, text, x, y, w, h, color):
        self.text = text
        self.rect = pygame.Rect(x, y, w, h)
        self.color = color

    def draw(self):
        pygame.draw.rect(screen, self.color, self.rect, border_radius=15)

        txt = font.render(self.text, True, (255, 255, 255))
        screen.blit(txt, (self.rect.x + 20, self.rect.y + 10))

    def click(self, pos):
        return self.rect.collidepoint(pos)


play = Button("Грати", 200, 100, 200, 60, (0, 150, 0))
settings = Button("Налаштування", 200, 180, 200, 60, (0, 100, 255))
exit = Button("Вийти", 200, 260, 200, 60, (200, 0, 0))

run = True

while run:
    screen.fill((30, 30, 30))

    play.draw()
    settings.draw()
    exit.draw()

    for e in pygame.event.get():
        if e.type == pygame.QUIT:
            run = False

        if e.type == pygame.MOUSEBUTTONDOWN:
            if play.click(e.pos):
                print("Старт гри")

            if settings.click(e.pos):
                print("Налаштування")

            if exit.click(e.pos):
                run = False

    pygame.display.update()

pygame.quit()