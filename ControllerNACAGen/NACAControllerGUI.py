from ViewNACAGen.NACAGenGUI import ProductForm
from ControllerNACAGen.NACAGenCFile import CONTROLLER_NACA_Gen
from System.Windows.Forms import Application,MessageBox

class ProductCont:
    def __init__(self):
        self.form=ProductForm()
        self.naca_cont=CONTROLLER_NACA_Gen()

        self.form.button.Click+=self.on_button_click

    def on_button_click(self,sender,args):
        cod1=self.form.input.Text.strip() # delete the spaces
        if (len(cod1)!=4):
            MessageBox.Show("NACA code must have exactly 4 digits") # we work with 4 digits codes
            return
        self.naca_cont.Graph(cod1) # if it is fine, show the airfoil

    def run(self): # start the GUI
        Application.Run(self.form)