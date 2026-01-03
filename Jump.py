import pygame
import time
from random import randint
pygame.init()
WIDTH=740
HEIGHT=423
screen=pygame.display.set_mode((WIDTH,HEIGHT))
bg=pygame.image.load("bg.png")
run=True
while run:
    for event in pygame.event.get():
        if event.type==pygame.QUIT:
            run=False
            

    screen.blit(bg,(0,0))
    pygame.display.update()
pygame.quit()