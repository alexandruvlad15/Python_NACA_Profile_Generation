from ViewNACAGen.NACAGenVFile import VIEW_NACA_Gen

def main():
    view_gen=VIEW_NACA_Gen() # import from View
    cod=view_gen.Read() # input (NACA code)
    view_gen.Show(cod) # output (NACA profile)


if __name__=="__main__":
     main() # compilation