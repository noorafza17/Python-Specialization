import pygame
import pgzrun
import random

TITLE="Good Shot Game"
WIDTH=1000
HEIGHT=600
screen=pygame.display.set_mode((WIDTH,HEIGHT))
pygame.display.set_caption("Game by Noor")

tiger=pygame.image.load("L33Pygame/images/images__1_-removebg-preview.png")
elephant=pygame.image.load("L33Pygame/images/image-removebg-preview (2) (1).png")
#grass=pygame.image.load("L33Pygame/images/photo-1526392587392-d1627b6c134a.jpg")
lion=pygame.image.load("L33Pygame/images/image-removebg-preview (1).png")
girrafe=pygame.image.load("L33Pygame/images/images-removebg-preview.png")


def draw():
    screen.fill("white")
    
    screen.blit(lion,(0,100))
    screen.blit(tiger,(100,100))
    screen.blit(elephant,(50,120))
    screen.blit(girrafe,(205,300))
    
    pygame.display.update()
#till when you want to keep it on your screen
run=True
while run:
    for i in pygame.event.get():
        if i.type==pygame.QUIT:
            run=False
    draw()


