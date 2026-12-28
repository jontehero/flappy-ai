import pygame
import neat
import time
import os 
import random

WIN_WIDTH = 600
WIN_HEIGHT = 800

##ladda bilderna av fågeln , förstora och gör till en lista , av växlande bilder
BIRD_IMGS = [pygame.transform.scale2x(pygame.image.load(os.path.join("imgs", "bird1.png"))), 
             pygame.transform.scale2x(pygame.image.load(os.path.join("imgs", "bird2.png"))),
             pygame.transform.scale2x(pygame.image.load(os.path.join("imgs", "bird3.png")))]

## LADDA BILDERNA  FÖR RÖR, GRUND, BAKGRUND
PIPE_IMG = pygame.transform.scale2x(pygame.image.load(os.path.join("imgs", "pipe.png")))
BASE_IMG = pygame.transform.scale2x(pygame.image.load(os.path.join("imgs", "base.png")))
BG_IMG = pygame.transform.scale2x(pygame.image.load(os.path.join("imgs", "bg.png")))


class Bird:
    IMGS = BIRD_IMGS
    MAX_ROTATION = 25 # max lutning i grader
    ROT_VEL = 20 # hur snabbt den roterar
    ANIMATION_TIME = 5 #hur länge varje frame visas


    def __init__(self, x, y): #init ger varje fågel sitt egna värde.
        self.x = x 
        self.y = y # x,y startposition för fågel
        self.tilt = 0 #aktuell lutning
        self.tick_count = 0
        self.vel = 0 #hastighet upp/ner
        self.height = y 
        self.img_count = 0 #har koll på aktuell bild
        self.img = self.IMGS[0]

    def jump(self): #funktion för hoppet (self):aktuell fågel som metod körs på atm
        self.vel = -10.5
        self.tick_count = 0
        self.height = self.y

    def move(self): #varje frame som flyttar fågeln
        self.tick_count += 1 #en tick är ett varv i spelloopen , en frame 

        # d: displacement(förflyttning) , hur många pixlar fågeln flyttar sig i aktuell frame

        d = self.vel*self.tick_count + 1.5*self.tick_count**2  #fysik formel , ger parabel rörelsebana

        #spärr
        if d >= 16:
            d =16 # max fart nedåt
        if d < 0:
            d -= 2

        self.y = self.y + d #förflyttning, ny höjd <- gammal höjd + förflyttning (d)

        if d < 0 or self.y < self.height + 50:
            if self.tilt < self.MAX_ROTATION:
                self.tilt = self.MAX_ROTATION
        else:
            if self.tilt > -90:
                self.tilt -= self.ROT_VEL
            
def draw(self):