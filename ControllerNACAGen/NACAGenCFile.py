from ModelNACAGen.NACAGenMFile import MODEL_NACA_Gen
import matplotlib.pyplot as plt

class CONTROLLER_NACA_Gen:

    def Graph(self,NACA_code):
        model_gen=MODEL_NACA_Gen() # import from Model
        x,ygv,xu,yu,xl,yl=model_gen.Define_Profile(NACA_code) # get the results

        plt.figure(figsize=(10,4)) # window
        plt.plot(x,ygv) 
        plt.plot(xu,yu)
        plt.plot(xl[::-1],yl[::-1]) # from end to start for lower surface
        plt.title(f"NACA Profile {NACA_code}") # add the title
        plt.axis('equal') # proportional
        plt.grid() # add grids
        plt.show() # show the airfoil