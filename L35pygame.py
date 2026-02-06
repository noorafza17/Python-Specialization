import pygame
import pgzrun
import random
pygame.init()
TITLE="Good Shot Game"
WIDTH=1000
HEIGHT=1000
screen=pygame.display.set_mode((WIDTH,HEIGHT))
pygame.display.set_caption("Game by Noor")

plane=pygame.image.load("L33Pygame/images/aircraftt.png")
planerect=plane.get_rect()

def draw():
    screen.fill("green")
    screen.blit(plane,planerect)
    pygame.display.update()
#till when you want to keep it on your screen
def moveplane():
    planerect.x=random.randint(50,450)
    planerect.y=random.randint(50,450)




run=True
while run:
    for i in pygame.event.get():
        if i.type==pygame.QUIT:
            run=False
        if i.type==pygame.MOUSEBUTTONDOWN:
            if planerect.collidepoint(i.pos):
                moveplane()
    draw()
