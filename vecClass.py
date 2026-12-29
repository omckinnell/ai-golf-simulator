import math

class Vec:

    def __init__(self, x, y, z):

        self.x = float(x)
        self.y = float(y)
        self.z = float(z)

    #adds two vectors using "+" order does not matter
    def __add__(self, vecB):
        
        if isinstance(vecB, Vec):

            return Vec((self.x + vecB.x), (self.y + vecB.y), (self.z + vecB.z))
        
        raise TypeError(f"Can't add {type(vecB)} and a vector")
    
    #subtract two vectors using "-" order matters
    def __sub__(self, vecB):

        if isinstance(vecB, Vec):

            return Vec((self.x - vecB.x), (self.y - vecB.y), (self.z - vecB.z))
        
        raise TypeError(f"Can't subtract {type(vecB)} and a vector")
    
    #multiply a vector and a scalar using "*" order does not matter
    def __mul__(self, scalar):

        if isinstance(scalar, (float, int)):

            return Vec((self.x * float(scalar)), (self.y * float(scalar)), (self.z * float(scalar)))
        
        raise TypeError(f"Can't multiply {type(scalar)} and a vector")
    
    def __rmul__(self, scalar):

        return self * scalar
    
    #divide a vector by scalar using "/" order matters
    def __truediv__(self, scalar):
            
        if isinstance(scalar, (float, int)):
            
            try:

                return Vec((self.x / float(scalar)), (self.y / float(scalar)), (self.z / float(scalar)))
            
            except ZeroDivisionError as err:

                print("Cannot divide by zero")

        raise TypeError(f"Can't divide vector by {type(scalar)}")
    
    def __repr__(self):
        
        return f"Vector: ({self.x}, {self.y}, {self.z})"

#returns length of vector
def mag(a):
    
    if isinstance(a, Vec):

        return (a.x ** 2 + a.y ** 2 + a.z ** 2) ** 0.5
    
    raise TypeError("input needs to be a vector")
    
#returns a vector in same direction with mag of 1
def norm(a):

    if isinstance(a, Vec):

        return a / mag(a)
    
    raise TypeError("input needs to be a vector")

#takes the length that both vectors have "in line" with each other, order does not matter
def dot(a, b):

    if isinstance(a, Vec) and isinstance(b, Vec):

        return (a.x * b.x + a.y * b.y + a.z * b.z)
    
    raise TypeError("both inputs need to be vectors")

#gives vector that is perpendicular to both inputs, order matters
def cross(a, b):

    if isinstance(a, Vec) and isinstance(b, Vec):

        return Vec(((a.y * b.z) - (a.z * b.y)), ((a.z * b.x) - (a.x * b.z)), ((a.x * b.y) - (a.y * b.x)))
    
    raise TypeError("both inputs need to be vectors")


def rotate(v ,angle_degrees):
    angle_radians = math.radians(angle_degrees)
    cos_theta = math.cos(angle_radians)
    sin_theta = math.sin(angle_radians)
    x_rotated = v.x * cos_theta - v.y * sin_theta
    y_rotated = v.x * sin_theta - v.y *cos_theta

    return Vec(x_rotated,y_rotated, v.z)
