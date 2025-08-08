import clr
clr.AddReference("System.Windows.Forms") # GUI
clr.AddReference("System.Drawing") # Images, Colors etc

from System.Windows.Forms import Form,Button,Label,TextBox
from System.Drawing import Point,Size,Image,Color
from System.Windows.Forms import FormBorderStyle,ImageLayout,FormStartPosition

import os

class ProductForm(Form): # define the window
    def __init__(self):
        Form.__init__(self) # base class
        self.Size=Size(800,400) # dimensions
        self.FormBorderStyle=FormBorderStyle.FixedSingle # resize
        self.StartPosition=FormStartPosition.CenterScreen # positioned in the center
    
        bg_path=os.path.join(os.path.dirname(__file__),'..','Image.jpg') # searching for the image
        if (os.path.exists(bg_path)): # if we find it
            self.BackgroundImage=Image.FromFile(bg_path) # set it as background
            self.BackgroundImageLayout=ImageLayout.Stretch # stretched
        
        # label with instructions
        self.label=Label()
        self.label.Text="Introduce NACA code (4 digits):"
        self.label.Location=Point(400,40)
        self.label.ForeColor=Color.White
        self.label.BackColor=Color.Black
        self.label.AutoSize=True
        self.label.Width=100
        self.label.Height=30
        self.Controls.Add(self.label) # add to window

        # input
        self.input=TextBox()
        self.input.Location=Point(400,55)
        self.input.Width=100
        self.input.Height=30
        self.input.ForeColor=Color.LightBlue
        self.input.BackColor=Color.Black
        self.Controls.Add(self.input)

        # compilation button
        self.button=Button()
        self.button.Text="Compute!"
        self.button.Location=Point(430,200)
        self.button.ForeColor=Color.Purple
        self.button.BackColor=Color.LightGray
        self.button.Width=80
        self.button.Height=60
        self.Controls.Add(self.button)

    

        