from vecClass import*
from pygame import*
import math
import random
dt = 0.01
f = -0.015
radius = 0.021335
mass = 0.045
line_length = 1000
t = 0
step = 10
line_angle_degrees = 90
standardDeviation = 0.1



hole_center = Vec(0,0, 0)
hill_pos = Vec(-0.75,-2,0)
valley_pos = Vec(0.5,2,0)

class Ball:

    def __init__(self, launch_speedx, launch_speedy):
        
        
        self.launch_speedx = launch_speedx
        self.launch_speedy = launch_speedy
        velx = launch_speedx #changes launch speed into X velocity
        vely = launch_speedy #changes launch speed into Y velocity

        
        self.v = Vec(velx, vely, 0) #set velocity
        self.r = Vec(0, -2.8, 0) #set position

        self.mass = mass #set mass
        self.radius = radius #set radius
        self.area = math.pi * self.radius**2

        self.t = t #set time
        self.landed = False

        self.max_height = 0 #set variable for max height
        self.hit_max_height = False #set state of hitting max height
        
    
    
    def rightline_collision(self):
        if self.r.x > 1.45:
            return True
        
        
        # Create rects for the line and the ball
        return False
    def leftline_collision(self):
        if self.r.x < -1.45:
            return True
        
        return False
        
    def topline_collision(self):
        if self.r.y > 2.95:
            return True
        
        
        # Create rects for the line and the ball
        return False
    def bottomline_collision(self):
        if self.r.y < -2.95:
            return True
        return False
    
    def collide(self, wallNorm):
        C = 1 - 0.2 * abs(dot(norm(self.v),wallNorm))
        v2perp = dot(self.v, wallNorm) * wallNorm
        self.v = C*(self.v - 2*v2perp)
        self.r = self.prevpos

    def leftWallRight(self):
        
        if self.r.y > -1 and self.r.y < 1 and self.r.x <= -0.45 and self.r.x > -0.5 and self.v.x < 0:
             return True
        
    def leftWallLeft(self):
        if self.r.y > -1 and self.r.y < 1 and self.r.x >= -0.55 and self.r.x < -0.45 and self.v.x > 0:
             return True
        
    def rightWallRight(self):
        
        if self.r.y > -1 and self.r.y < 1 and self.r.x < 0.55 and self.r.x > 0.5 and self.v.x < 0:
             return True
        
    def rightWallLeft(self):
        if self.r.y > -1 and self.r.y < 1 and self.r.x <= 0.5 and self.r.x > 0.45 and self.v.x > 0:
             return True
        
    def bottomWallBottom(self):
        if self.r.y < -0.95 and self.r.y >= -1.05 and self.r.x < 0.5 and self.r.x > -0.5 and self.v.y > 0:
            return True
    def bottomWallTop(self):
        if self.r.y < -0.95 and self.r.y >= -1.05 and self.r.x < 0.5 and self.r.x > -0.5 and self.v.y < 0:
            return True
        
        

    
    def update(self):

        def move(self):

            for i in range(int(step)):
                fHV = Vec(0,0,0)
                self.hole_radius = (((-1/32)*(mag(self.v))) + 0.05)
                self.prevpos = self.r
                H = self.r - hill_pos
                V = self.r - valley_pos
                speedDirection = norm(self.v)
                if mag(H) < 0.75 and mag(H) > 0.375:
                    fHV = norm(H)*(0.05/mag(H))
                    
                if mag(H) < 0.375:
                    fHV = norm(H)*(0.2*mag(H))

                if mag(V) < 0.75 and mag(V) > 0.375:
                    fHV = norm(V) *- (0.05/mag(V))

                if mag(V) < 0.375:
                    fHV = norm(V) *- (0.2*mag(V))
                
                fA = fHV + (speedDirection * f)
                fA = fA/mass 
                
                
                     
                     
                
                self.a = (fA) 

                
                
            
            # Check if the ball's radius falls within the range
                

                # If the ball is within the range, it disappears
                if self.landed == False:
                    
                    self.v += self.a * dt #update vel based on accel
                    self.r += self.v * dt #update position based on vel
                    self.t += dt #update time
                if mag(self.r - hole_center) < self.hole_radius:
                    
                    self.landed = True
                     

                if self.leftline_collision(): #check if ball has landed
                        lwN = Vec(1,0,0)
                        lwN = rotate(lwN, random.gauss(0,standardDeviation))
                        self.collide(lwN)
                        
                if self.topline_collision(): #check if ball has landed
                        twN = Vec(0,-1,0)
                        twN = rotate(twN, random.gauss(0,standardDeviation))
                        self.collide(twN)
                if self.rightline_collision():
                        rwN = Vec(-1,0,0)
                        rwN = rotate(rwN, random.gauss(0,standardDeviation))
                        self.collide(rwN)
                if self.bottomline_collision():
                        bwN = Vec(0,1,0)
                        bwN = rotate(bwN, random.gauss(0,standardDeviation))
                        self.collide(bwN)

                if self.leftWallRight():
                        lwN = Vec(1,0,0)
                        lwN = rotate(lwN, random.gauss(0,standardDeviation))
                        self.collide(lwN)
                if self.leftWallLeft():
                        rwN = Vec(1,0,0)
                        rwN = rotate(rwN, random.gauss(0,standardDeviation))
                        self.collide(rwN)
                if self.rightWallLeft():
                    rwN = Vec(1,0,0)
                    rwN = rotate(rwN, random.gauss(0,standardDeviation))
                    self.collide(rwN)
                if self.rightWallRight():
                    lwN = Vec(1,0,0)
                    lwN = rotate(lwN, random.gauss(0,standardDeviation))
                    self.collide(lwN)
                if self.bottomWallBottom(): 
                    bwN = Vec(0,1,0)
                    bwN = rotate(bwN, random.gauss(0,standardDeviation))
                    self.collide(bwN)
                if self.bottomWallTop():
                    bwN = Vec(0,-1,0)
                    bwN = rotate(bwN, random.gauss(0,standardDeviation))
                    self.collide(bwN)

                    
                if mag(self.v)< 0.03:
                    self.landed = True
                    return

                
                    
           
        move(self)