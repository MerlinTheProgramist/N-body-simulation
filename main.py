from sqlite3 import Timestamp
import pygame
from pygame import Rect

import numpy as np
import math
import random

from cfn import *
from BodyClass import NBody
from UI import Slider, InfoBox

from generateSystem import load_system

black = (0,0,0)
white = (255,255,255)

colors ={
"cyan": (0,191,230),
"grey": (128,128,128),
"red": (255, 0, 0),
"yellow": (255, 246, 44)
}


"""   
    Body("Sun", colors["yellow"], 40, 500, np.float32([300,400]), np.float32([0,0])),
    Body("Earth", colors["cyan"], 10, 20, np.float32([300,200]), np.float32([1.5,0])),
    Body("Moon", colors["grey"], 3, 1, np.float32([300,250]), np.float32([2.3,0]))
    #Body("JamesWeb Tel", grey, 3, 0.00001, np.float32([700,500]), np.float32([0,2]))
    ])

"""

pygame.init()


FONT = pygame.font.SysFont('Fira Code Retina Nerd Font Complete Mono.ttf', 48)
INFOFONT = pygame.font.SysFont('Fira Code Retina Nerd Font Complete Mono.ttf', 30)

Screen = pygame.display.set_mode([cam_w,cam_h])
clock = pygame.time.Clock()

LineSurface = pygame.Surface((cam_w,cam_h))
UISurface = pygame.Surface((cam_w,cam_h))
LineSurface.set_colorkey((0,0,0))
UISurface.set_colorkey((0,0,0))


if(__name__ == "__main__"):

    planetarySystem = load_system()

    cameraPos = np.float32([0,0])
    cameraStep = 6

    TimeSlider = Slider([50,50],[320,40],10,TimeStep,FONT)
    infoBox = None

    holdToCreate = None

    lines=True

    running = True
    
    dt = 0
    while running:
        Screen.fill(black)
        UISurface.fill(black)

        ###----INPUTS
        for event in pygame.event.get():
            if(event.type == pygame.QUIT):
                running = False
            elif event.type == pygame.KEYDOWN:
                if event.key == pygame.K_i:
                    lines = not lines
                if event.key == pygame.K_SPACE:
                    TimeStep=0

                
            elif(event.type == pygame.MOUSEBUTTONDOWN):
                
                if(pygame.mouse.get_pressed()[0]):
                    Timestep=TimeSlider.Event()

                    clicked = planetarySystem.get_pos_body(pygame.mouse.get_pos()+cameraPos)
                    if(clicked):
                        infoBox = InfoBox(clicked, INFOFONT)
                    else:
                        infoBox=None


                if(pygame.mouse.get_pressed()[2]):
                    holdToCreate = NBody(
                    "Body "+ str(len(planetarySystem.planets)+1),#name
                    random.choice(list(colors.values())),#color
                    1,#radious
                    0.1,#mass
                    np.float32(event.pos),#pos
                    0# velocity
                    )


            elif(event.type == pygame.MOUSEBUTTONUP):
                if(holdToCreate):
                    holdToCreate.pos+=cameraPos
                    planetarySystem.planets.append(holdToCreate)
                    holdToCreate=None
                
        if(holdToCreate):
            if pygame.mouse.get_pressed(): 
                holdToCreate.AddMass(.5)
            
            pygame.draw.circle(Screen, holdToCreate.color, np.int_(holdToCreate.pos), holdToCreate.r)

        moves = pygame.key.get_pressed()
        if moves[pygame.K_w]:   
            cameraPos[1] -= cameraStep
        if moves[pygame.K_s]:   
            cameraPos[1] += cameraStep
        if moves[pygame.K_a]:   
            cameraPos[0] -= cameraStep
        if moves[pygame.K_d]:   
            cameraPos[0] += cameraStep
        ###------ INPUTS END

        

        planetarySystem.UpdatePositions(dt)
        planetarySystem.DrawObjects(Screen, LineSurface,lines,cameraPos)

        TimeSlider.render(UISurface)
        if infoBox:
            infoBox.render(UISurface)

        Screen.blit(UISurface,(0,0))
        

        #pixel(LineSurface, (0,255,0), planet.pos)
        pygame.display.update()

        dt = clock.tick(FPS)

        
# dx = (otherBodie.pos[0] - self.pos[0])
#         dy = (otherBodie.pos[1] - self.pos[1])
#         d = math.sqrt((dx**2) + dy **2)
#         F = (cfn.G * otherBodie.mass * self.mass) / (d**2)

#         if(d <= self.r+otherBodie.r):
#             return np.array([0,0]), True#True for collided

#         angle = math.atan2(dy, dx)
#         fx = math.cos(angle) * F / self.mass * cfn.TimeStep
#         fy = math.sin(angle) * F / self.mass * cfn.TimeStep

#         return np.array([fx,fy]), False# False for not collided
