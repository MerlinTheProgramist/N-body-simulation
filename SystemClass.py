import numpy as np
import pygame
import math as m

from BodyClass import NBody


def pixel(surface, color, pos):
    surface.fill(color, (pos, (1, 1)))

class PlanetSystem():
    def __init__(self,planets:list[NBody]):
        self.planets = planets
        #for planet in self.planets:
            #print(planet.name)

    
    def UpdatePositions(self, dt):
        '''
            updates the position of all N-bodies based of thier positions and initial velocities
        '''
        #print(dt)
    
        for planet in self.planets:#loop for adding velocity
            #print(planet.name)
            finalAcc = np.float32([0,0])
            collided = False
            for otherBody in self.planets:
                if(planet == otherBody): continue

                Acc, collided = planet.getAttraction(otherBody)
                if(collided):
                    self.Collision([planet, otherBody])
                finalAcc += Acc
            planet.addVel(finalAcc, dt)

        for planet in self.planets:#loop for setting positions
            planet.updatePos(dt)

    def DrawObjects(self,Screen,LineSurface,lines,CameraPos):
        for planet in self.planets:
            pygame.draw.circle(Screen, planet.color, np.int_(planet.pos-CameraPos), planet.r)
            pixel(LineSurface, (255,255,255), planet.pos-CameraPos)

            if DEBUG: pygame.draw.line(Screen,(255,0,0),np.int_(planet.pos-CameraPos),np.int_(planet.pos-CameraPos +planet.vel*15))
        if(lines):
            Screen.blit(LineSurface,(0,0)-CameraPos)

    def Collision(self, bodies):
        body1, body2 = bodies
        if(body1.r > body2.r):
            if(body2 in self.planets):
                body1.AddMass(body2.mass)
                body1.vel+=body2.vel*(body2.mass/body1.mass)*2
                self.planets.remove(body2)
        else:
            if(body1 in self.planets):
                body2.AddMass(body1.mass)
                body2.vel+=body1.vel*(body1.mass/body2.mass)*2
                self.planets.remove(body1)

    def get_pos_body(self,pos):
        for p in self.planets:
            if(m.dist(pos,p.pos) <= p.r):
                return p
        return None

    def __str__(self):
        return '\n'.join([str(o) for o in self.planets])