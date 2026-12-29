import sys
import pygame as p
from vecClass import *
from customHolePhysics import *
import math
import random
running = True
generation = True
generationCounter = 0
lowRandom = -5
green = (0,255,0)
highRandom = 5
width, height = 800, 800
holeCenterx, holeCentery = 400, 400
screen = p.display.set_mode((width, height))
black = (0, 0, 0)
projectiles = []
for i in range(1000):
    
    projectiles.append(Ball(random.uniform(-5,5),random.uniform(-5,5)))

def fitness(projectile):
    screenPosy = 400 - (projectile.r.y*100)
    screenPosx = 400 + (projectile.r.x*100)
    
    
    distance = math.sqrt((holeCenterx - screenPosx)**2+(holeCentery-screenPosy)**2)
    return distance
while running:
    while generation:
        for event in p.event.get():
            if event.type == p.QUIT:
                p.quit()
                sys.exit()

        screen.fill((255,0,0))
        course = p.Rect(0,0,300,600)
        course.center = (width/2,height/2)
        p.draw.rect(screen, (50,255,180), course)
        p.draw.circle(screen, black, (400,400), 5)
        p.draw.circle(screen, green, (325,600), 75)
        p.draw.circle(screen, green, (450,200), 75)
        p.draw.line(screen, (0,0,0), (350,500), (350,300), 1)
        p.draw.line(screen, (0,0,0), (450,500), (450,300), 1)
        p.draw.line(screen, (0,0,0), (350,500), (450,500), 1)
        for projectile in projectiles:
            displaypos = projectile.r * 100
            projectile.update()
            
            p.draw.circle(screen, (255,255,255), (400 + displaypos.x, 400 - displaypos.y), 5)  # Draw the projectile as a circle
        
        
        
        p.display.flip()
        p.time.Clock().tick(60)
        
        if all(ball.landed for ball in projectiles):
            generation = False
        

    projectiles = sorted(projectiles, key=lambda x: fitness(x))
     
    generationCounter += 1
    longestRangeProjectile = projectiles[0]
    bestSpeedx = longestRangeProjectile.launch_speedx
    bestSpeedy = longestRangeProjectile.launch_speedy
    bestDistance = longestRangeProjectile.r.x

    bestProjectiles = []
    bestProjectiles = projectiles[:200]
    print(bestProjectiles[0].launch_speedx, bestProjectiles[0].launch_speedy)

    newGen = []
    for _ in range(800):
        parent1 = random.choice(bestProjectiles)
        
        new_speedx = (parent1.launch_speedx)  # Crossover
        new_speedy = (parent1.launch_speedy)
        # Mutation
        new_speedx *= random.uniform(0.9, 1.1)
        new_speedy *= random.uniform(0.9, 1.1)
        newGen.append(Ball(new_speedx, new_speedy))
    
    # Keep the top projectiles
    for s in bestProjectiles:
        newGen.append(Ball(s.launch_speedx, s.launch_speedy))

    # Update projectiles for next generation
    projectiles = newGen
    generation = True

   
   
    # projectiles.clear()
    # projectiles.append(Ball((bestSpeedx), bestSpeedy))
    

    
    


    # for i in range(99):
    #     projectiles.append(Ball(((random.gauss(bestSpeedx, 0.1/generationCounter))), random.gauss(bestSpeedy, 0.1/generationCounter)) )

    # generation = True
    