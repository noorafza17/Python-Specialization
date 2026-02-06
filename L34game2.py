import pygame
pygame.init()
WIDTH=1200
HEIGHT=600

#we are defining the window size
surface=pygame.display.set_mode((WIDTH,HEIGHT))
pygame.display.set_caption("Game by Noor")

pic=pygame.image.load("L33Pygame/images/private-jet-flies-sky-luxury-plane-isolated-transparent-background-commercial-aircraft-small-airplane-modern-transport-344397985.webp")

x,y=30,30
sqwidth,sqheight=60,60

run=True
while run:
    for i in pygame.event.get():
        if i.type==pygame.QUIT:
            run=False

    pressed=pygame.key.get_pressed()
    if pressed[pygame.K_LEFT]:
        x=x-2
    if pressed[pygame.K_RIGHT]:
        x=x+2
    if pressed[pygame.K_UP]:
        y=y-2
    if pressed[pygame.K_DOWN]:
        y=y+2
    
    surface.fill("white")
    #pygame.draw.rect(surface,"green",(x,y,sqwidth,sqheight))
    surface.blit(pic,(x,y))
    pygame.display.update()
#maam ka apna game