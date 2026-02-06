import pygame
pygame.init()#pygame constructor: loads all the functions realted to pugamne
WIDTH=1200
HEIGHT=600

#we are defining the window size
surface=pygame.display.set_mode((WIDTH,HEIGHT))
pygame.display.set_caption("Scenery by Noor")

bg=pygame.image.load("L33Pygame\images\mountains.jpg")
moon=pygame.image.load("L33Pygame\images\image-removebg-preview.png")

run=True
while run:
    for i in pygame.event.get():
        if i.type==pygame.QUIT:
            run=False
    surface.fill("white")
    surface.blit(bg,(0,0))
    surface.blit(moon,(50,50))
    pygame.display.update()


