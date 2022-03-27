import math
import numpy as np
from pygame import Vector2

import cfn

class NBody():
    def __init__(self, name, color, radious, mass, pos, v):
        self.name = name
        self.color = color
        self.mass = mass
        self.pos = pos
        self.vel = v
        self.r = radious
        self.density = ((self.r**2) * math.pi)/self.mass;

    def AddMass(self,mass):
        self.mass+=mass
        self.r = math.sqrt((self.mass*self.density)/math.pi)

    def addVel(self, addvel, dt):
        self.vel += addvel * dt

    def updatePos(self, dt):
        self.pos += self.vel * dt * cfn.TimeStep

    def getAttraction(self, otherBodie) -> tuple[Vector2,bool]:
        dx = (otherBodie.pos[0] - self.pos[0])
        dy = (otherBodie.pos[1] - self.pos[1])
        d = math.sqrt((dx**2) + dy **2)
        F = (cfn.G * otherBodie.mass * self.mass) / (d**2)

        if(d <= self.r+otherBodie.r):
            return ([0,0], True)#True for collided

        angle = math.atan2(dy, dx)
        fx = math.cos(angle) * F / self.mass * cfn.TimeStep
        fy = math.sin(angle) * F / self.mass * cfn.TimeStep

        return ([fx,fy], False)# False for not collided



    def __str__(self):
        return str(vars(self))
