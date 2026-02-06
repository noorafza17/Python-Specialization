import pygame
pygame.init()
WIDTH=500
HEIGHT=500


surface=pygame.display.set_mode((WIDTH,HEIGHT))
pygame.display.set_caption("My First Game Screen")

pic=pygame.image.load("L33Pygame/images/istockphoto-1411481752-612x612.jpg")

run=True
while run:
    for i in pygame.event.get():
        if i.type==pygame.QUIT:
            run=False
    surface.fill("grey")

    surface.blit(pic,(0,0))
    pygame.display.update()
