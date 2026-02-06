import pygame
import pgzrun
import random
pygame.init()
font=pygame.font.Font(None,60)
TITLE="Good Shot Game"
WIDTH=1000
HEIGHT=1000
screen=pygame.display.set_mode((WIDTH,HEIGHT))
pygame.display.set_caption("Game by Noor")

hello=""


plane=pygame.image.load("L33Pygame/images/aircraftt.png")
planerect=plane.get_rect()

def draw():
    screen.fill("green")
    screen.blit(plane,planerect)
    #screen.draw.text(message,(50,50),color="black")
    if hello:
        text=font.render("Good Shot",True,"black")
        screen.blit(text,(50,50))
    else:
        text=font.render("Missed Shot",True,"black")
        screen.blit(text,(50,50))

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
                hello=True
                moveplane()
            else: 
                hello=False
                
    draw()
