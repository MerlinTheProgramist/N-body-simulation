import json
from BodyClass import NBody
from SystemClass import PlanetSystem
from pygame import Vector2

from cfn import *
import math as m


def load_system(path:str="./SunSys.json")-> PlanetSystem:
    planets = []

    data = json.load(open(path,"r"))

    for nbody in data["Planets"]:
        
        planets.extend(load_planets(nbody))

    
    
    return PlanetSystem(planets)

def load_planets(center:dict, master_pos=[0,0],master_vel=[0,0])->list[NBody]:
    planets=[]

    mass = center["earth_masses"]*EM
    pos = vecAdd(master_pos, center["pos"])
    real_pos =  [pos[0]*AU+int(cam_w/2),pos[1]*AU+int(cam_h/2)]
    vel = vecAdd(center["vel"], master_vel)

    if(center["name"] == "Earth"):
        vel = [0, m.sqrt(3328.90*G / real_pos[1])]
        
    planets.append(
        NBody(center["name"],center["colour"],center["radious"],mass,Vector2(real_pos),Vector2(vel))
    )

    if ("orbiters" in center.keys() and len(center["orbiters"])>0):
        for orbiter in center["orbiters"]:
            planets.extend(load_planets(orbiter, pos, vel))
    
    return planets

if __name__ =="__main__":
    print(load_system())


def vecAdd(a,b):
    return [a[0]+b[0],a[1]+b[1]]


