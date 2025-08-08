import numpy as np # we are going to use arrays

class MODEL_NACA_Gen:

    def Define_Profile(self,NACA_code): # determine the needed functions for graph
        m=int(NACA_code[0])/100 # maximum camber
        p=int(NACA_code[1])/10 # position of maximum camber
        t=int(NACA_code[2:4])/100 # thickness

        x=np.linspace(0,1,2000) # vector of points on the airfoil

        def yg(x): # thickness distriibution
            return 5*t*(0.2969*x**0.5-0.1260*x-0.3516*x**2+0.2843*x**3-0.1015*x**4)
        
        ys=np.zeros(2000) # mean camber line
        dysdx=np.zeros(2000) # slope of the camber
        for i in range(2000):
            if x[i]<=p:
                ys[i]=m/p**2*(2*p*x[i]-x[i]**2)
                dysdx[i]=2*m/p**2*(p-x[i])
            else:
                ys[i]=m/(1-p)**2*((1-2*p)+2*p*x[i]-x[i]**2)
                dysdx[i]=2*m/(1-p)**2*(p-x[i])

        theta=np.arctan(dysdx)
        ygv=yg(x) # keep in mind the values of yg function

        # upper surface
        xu=x-yg(x)*np.sin(theta)
        yu=ys+yg(x)*np.cos(theta)

        # lower surface
        xl=x+yg(x)*np.sin(theta)
        yl=ys-yg(x)*np.cos(theta)

        return x,ygv,xu,yu,xl,yl

        
                
    