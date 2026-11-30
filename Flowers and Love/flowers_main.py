import sys
import pygame
from list_task import *

WIDTH = 540
HEIGHT = 600

BG_TAN = (252,232,177)
BLACK = (41,29,4)


def main():
    try:
        pygame.init()

        bottom_image = pygame.image.load("flower_bottom.png")
        screen = pygame.display.set_mode((640, 512))
        clock = pygame.time.Clock()
        running = True

        
    finally:
        pygame.quit()



if __name__=="__main__":
    main()
