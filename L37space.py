import pygame
pygame.font.init()
WIDTH=900
HEIGHT=600
playerspeed=1
bulletspeed=2
yellowbullet=[]
redbullet=[]
#for i in range(0,10):
    #score=0
    
screen=pygame.display.set_mode((WIDTH,HEIGHT))
#setting the width and height of window
pygame.display.set_caption("Space Invader Game by Noor")
shipwidth=70
shipheight=70
border=pygame.Rect(450,0,30,600)
#450,0 is coordinates and 30,600 are height and width 
font=pygame.font.SysFont("times new roman",50)
#display on screen e.g. health

#rotate=270,scale for size and ship widht and hieght for
red_ship=pygame.transform.rotate(pygame.transform.scale(pygame.image.load("L33Pygame/spaceinvader/redship.png"),(shipwidth,shipheight)),270)
yellow_ship=pygame.transform.rotate(pygame.transform.scale(pygame.image.load("L33Pygame/spaceinvader/yellowship.png"),(shipwidth,shipheight)),90)

bgg=pygame.image.load("L33Pygame/spaceinvader/bg.png")
#placing the picture
yellow=pygame.Rect(20,300,shipwidth,shipheight)
red=pygame.Rect(800,300,shipwidth,shipheight)

def draw():
    screen.blit(bgg,(0,0))
    screen.blit(red_ship,(red.x,red.y))
    #coordinates
    screen.blit(yellow_ship,(yellow.x,yellow.y))
    for bullets in yellowbullet:
        pygame.draw.rect(screen,"yellow",bullets)
    for bullets in redbullet:
        pygame.draw.rect(screen,"red",bullets)

def movementr(keypress):
    if keypress[pygame.K_LEFT]:
        red.x-=playerspeed
    if keypress[pygame.K_RIGHT]:
       red.x+=playerspeed
    if keypress[pygame.K_UP]:
        red.y-=playerspeed
    if keypress[pygame.K_DOWN]:
        red.y+=playerspeed
    
def movementy(keypress):
    if keypress[pygame.K_w]:#up
        yellow.y-=playerspeed
    if keypress[pygame.K_a]:#left
        yellow.x+=playerspeed
    if keypress[pygame.K_d]:#right
        yellow.x-=playerspeed
    if keypress[pygame.K_s]:#down
        yellow.y+=playerspeed

def movementbullet(yellowbullet,redbullet):
    global bulletspeed
    for bullet in yellowbullet:
        bullet.x+=bulletspeed
        if red.colliderect(bullet):
            yellowbullet.remove(bullet)
            #score=score+1
        elif bullet.x>WIDTH:
            yellowbullet.remove(bullet)

    for bullet in redbullet:
        bullet.x-=bulletspeed
        if yellow.colliderect(bullet):
            redbullet.remove(bullet)
            #score=score+1
        elif bullet.x<0:
            redbullet.remove(bullet)
        
run=True
while run:
    for i in pygame.event.get():
        if i.type==pygame.QUIT:
            run=False
        if i.type==pygame.KEYDOWN:
            if i.key==pygame.K_LSHIFT:
                bullet=pygame.Rect(yellow.x+(shipwidth//2),yellow.y+(shipheight//2)-1,10,5)
                yellowbullet.append(bullet)
            if i.key==pygame.K_RSHIFT:
                bullet=pygame.Rect(red.x+(shipwidth//2),red.y+(shipheight//2)-1,10,5)
                redbullet.append(bullet)
            

    draw()
    keypress=pygame.key.get_pressed()#detect which key is getting pressed
    movementr(keypress)
    movementy(keypress)
    movementbullet(yellowbullet,redbullet)

    #updates the screen
    pygame.display.update()


