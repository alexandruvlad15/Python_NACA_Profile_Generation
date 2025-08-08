from ControllerNACAGen.NACAGenCFile import CONTROLLER_NACA_Gen

class VIEW_NACA_Gen:
       
       def Read(self): # read the NACA code (4 digits)
              code=input("Introduce the NACA code (4 digits): ")

              while (len(code)!=4): # we have to ensure that the code has exactly 4 digits
                     print("NACA code has to have exactly 4 digits")
                     code=input("Introduce the NACA code (4 digits): ")
              return code
       
       def Show(self,NACA_code): # show the result - the airfoil
              cont_gen=CONTROLLER_NACA_Gen() # import from Controller
              cont_gen.Graph(NACA_code) # show the graph

       