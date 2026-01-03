import pygame
import time
from random import randint
pygame.init()
WIDTH=740
HEIGHT=423
screen=pygame.display.set_mode((WIDTH,HEIGHT))
bg=pygame.image.load(r"/home/asmee/projects/jetleran/Pygame/Jump game/bg.jpg")
run=True
clock=pygame.time.Clock()
while run:
    clock.tick(60)
    for event in pygame.event.get():
        if event.type==pygame.QUIT:
            run=False
            

    screen.blit(bg,(0,0))
    pygame.display.update()
pygame.quit()
