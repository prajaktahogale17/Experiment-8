



class shape:
    def area(self):
        pass

class rectangle(shape):
        def __init__(self, l, b):
            self.length=l 
            self.breadth=b
    
        def area(self):
            result = self.length*self.breadth
            print("Area of rectangle is :",result)
               
class circle(shape):
        def __init__(self,r):
           self.radius=r

        def area(self):
           result= 3.13* self.radius * self.radius
           print("Area of circle is :",result)
               
class square(shape):
        def __init__(self,s):
                self.side=s

        def area(self):
            result=self.side*self.side
            print("Area of square is :", result)

                    
class triangle(shape):
        def __init__(self,h,b):
            self.height=h
            self.base=b
            
        def area(self):
            result=0.5*self.base*self.height
            print("Area of triangle is :", result)  


r1=rectangle(10,12)
c1=circle(5)
s1=square(4)
t1=triangle(6,8)
    
r1.area()
c1.area()
s1.area()
t1.area()


