#efter projekt byt ut neat mot egen evolution , evals, fitness, byt evo mot backprop (SGD)
#
import pygame
import neat
import time
import os 
import random

WIN_WIDTH = 500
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
            
    def draw(self, win): #window
        self.img_count += 1 #håller koll på hur många frames vi visat en bild
        #vilken bild som bör visas beroende på img count (frame)
        if self.img_count < self.ANIMATION_TIME:
            self.img = self.IMGS[0]
        elif self.img_count < self.ANIMATION_TIME*2:
            self.img = self.IMGS[1]
        elif self.img_count < self.ANIMATION_TIME*3:
            self.img = self.IMGS[2]
        elif self.img_count < self.ANIMATION_TIME*4:
            self.img = self.IMGS[1]
        elif self.img_count == self.ANIMATION_TIME*4+1:
            self.img = self.IMGS[0]
            self.img_count = 0
        # flaxande bild ska inte visas påväg ner
        if self.tilt <= -80:
            self.img = self.IMGS[1]
            self.img_count = self.ANIMATION_TIME*2

        rotated_image = pygame.transform.rotate(self.img, self.tilt)
        new_rect = rotated_image.get_rect(center=self.img.get_rect(topleft = (self.x, self.y)).center)
        win.blit(rotated_image, new_rect.topleft)

    def get_mask(self):
        return pygame.mask.from_surface(self.img)


class Pipe:
    GAP = 200
    VEL  = 5

    def __init__(self, x):
        self.x = x
        self.height = 0       

        self.top = 0
        self.bottom = 0
        self.PIPE_TOP = pygame.transform.flip(PIPE_IMG, False, True)
        self.PIPE_BOTTOM = PIPE_IMG

        self.passed =  False
        self.set_height()

    def set_height(self):
        self.height = random.randrange(50, 450)
        self.top = self.height - self.PIPE_TOP.get_height()
        self.bottom = self.height + self.GAP

    def move(self):
        self.x -= self.VEL

    def draw(self, win)
        win.blit
        
         
def draw_window(win, bird): #ritar vårat fönster
    win.blit(BG_IMG, (0,0))          #blit:rita
    bird.draw(win)
    pygame.display.update()

def main(): #main loop
    bird = Bird(200,200) #startpos
    win = pygame.display.set_mode((WIN_WIDTH, WIN_HEIGHT))
    clock = pygame.time.Clock()


    run = True
    while run: 
        clock.tick(30)
        for event in pygame.event.get(): #håller koll på event som musklick 
            if event.type == pygame.QUIT:
                run=False

        bird.move()
        draw_window(win, bird)
    pygame.quit()
    quit()

main()