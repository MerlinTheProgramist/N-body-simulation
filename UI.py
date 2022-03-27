import pygame
from pygame import Rect
from cfn import *
import sys

black = (0,0,0)
white = (255,255,255)



class Slider():
    
    def __init__(self, pos, size, extent, default, font):
        self.pos = pos
        self.width = size[0]
        self.height = size[1]
        self.multi = self.width / extent
        self.slideBox = Rect(self.pos[0],self.pos[1], self.width+10, self.height)
        self.pointPos=pos[0]

        self.value = default
        self.font = font
        #pygame.draw.rect(UISurface,white,self.slideBox)
        #pygame.draw.rect(UISurface,red,Rect(self.pos[0]+(self.width/2),self.pos[1],1,self.height))

    def Event(self):
        
        pos = pygame.mouse.get_pos()
        x = pos[0]
        y = pos[1]
        
        #if((not self.pos[1] <= y <= self.pos[1] + self.height) or (not self.pos[0] <= x <= self.pos[0]+self.width)):#if mouse over the slider
        if not(self.slideBox.collidepoint(pygame.mouse.get_pos())):
            return self.value
        a = x - self.pos[0]
        a = round(a / self.multi)
        
        #print(a)
        self.value = 3
        self.pointPos=x

        return self.value
    
    def render(self, UISurface):
        
        pygame.draw.rect(UISurface,white,self.slideBox)

        tImg = self.font.render(str(TimeStep), True, (20,20,20))
        UISurface.blit(tImg,(self.width/2+self.pos[0],self.pos[1]))
        pygame.draw.rect(UISurface,(255,20,25),Rect(self.pointPos, self.pos[1], 10, self.height))

class InfoBox():
    def __init__(self, planet, font):
        self.followPlanet = planet
        self.font = font
    
    def render(self,surface):
    
        text = [f"{key}: {val}" for key,val in vars(self.followPlanet).items()]
        
        lh = self.font.get_linesize()
        pos = self.followPlanet.pos
        padding = 10

        # draw box with rounded edges
        pygame.draw.rect(surface, (30,30,30), Rect(pos[0],pos[1], 2*padding+self.font.size(max(text,key=len))[0], len(text)*lh+2*padding), border_radius=10)

        for i in range(len(text)):
            surface.blit(
                self.font.render(text[i], True, (255,255,255)), 
                (pos[0]+padding, pos[1]+padding + i*lh)
            )


def round_arr(*elements)->str:
    arr = []
    for e in elements:
         arr.append(f"{e:2f}")
    return ', '.join(arr)


