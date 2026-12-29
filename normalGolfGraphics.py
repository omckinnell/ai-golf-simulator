import sys
import pygame as p
from vecClass import *
from normalGolfEngine import *
import random
running = True
generation = True
generationCounter = 0

width, height = 800, 600
screen = p.display.set_mode((width, height))
black = (0, 0, 0)
projectiles = []
def fitness(projectile):
    distance = abs(projectile.r.x - 160)
    horizontal_velocity = (abs(projectile.v.x))
    return distance + horizontal_velocity
for i in range(100):
    projectiles.append(Ball((random.uniform(0.0,90.0))))


while running:
    while generation:
        for event in p.event.get():
            if event.type == p.QUIT:
                p.quit()
                sys.exit()

        screen.fill((0,255,0))

        for projectile in projectiles:
            projectile.update()
            p.draw.circle(screen, black, (((int(projectile.r.x))), height - ((int(projectile.r.y)))), 5)  # Draw the projectile as a circle

        p.display.flip()
        p.time.Clock().tick(60)
        
        if all(ball.landed for ball in projectiles):
            generation = False
        

        
    projectiles = sorted(projectiles, key=lambda x: fitness(x))
     
    generationCounter += 1
    longestRangeProjectile = projectiles[0]
    bestAngle = longestRangeProjectile.launch_angle
    bestDistance = longestRangeProjectile.r.x
    projectiles.clear()
    projectiles.append(Ball((bestAngle)))
    

    print(projectiles[0].launch_angle) 
    print("Best Distance",bestDistance)
    
    
    
    for i in range(99):
        projectiles.append(Ball(((random.gauss(bestAngle, 5/generationCounter)))) )

    generation = True
    