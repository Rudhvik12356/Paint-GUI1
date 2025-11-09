from tkinter import *

class Paint:
    DEFAULTCOLOR = "black"
    DEFAULTPENSIZE = 5.0
    
    def __init__(self):
        self.screen = Tk()
        self.screen.title("Paint App")
        self.screen.geometry("700x700")
        self.screen.config(background="white", )

        self.menuBar = Menu(self.screen)
        self.file = Menu(self.menuBar, tearoff=0)
        self.file.add_command(label="New")
        self.file.add_command(label="Save")
        self.file.add_separator()
        self.file.add_command(label="Exit", command=self.screen.quit)
        self.menuBar.add_cascade(label="File", menu=self.file)
        
        self.edit = Menu(self.menuBar, tearoff=0)
        self.edit.add_command(label="Undo")
        self.edit.add_command(label="Redo")
        self.menuBar.add_cascade(label="Edit", menu=self.edit)

        self.screen.config(menu=self.menuBar)

        self.pen = Button(self.screen, text="Pen").grid(row=0, column=0, padx=5, pady=5)
        self.brush = Button(self.screen, text="Brush").grid(row=0, column=1, padx=5, pady=5)
        self.eraser = Button(self.screen, text="Eraser").grid(row=0, column=2, padx=5, pady=5)
        self.color = Button(self.screen, text="Color").grid(row=0, column=3, padx=5, pady=5)

        self.scaler = Scale(self.screen, from_ = 1,  to = 10, orient="horizontal")
        self.scaler.grid(row = 0, column=5)

        self.canvas = Canvas(self.screen, bg="white", width=700, height=600)
        self.canvas.grid(row=1, columnspan=6, pady=10)

        self.screen.mainloop()
        
    def setup(self):
        self.oldx, self.oldy = NONE, NONE
        self.lineWidth = self.scaler.get()
        self.color = self.DEFAULTCOLOR
        self.penSize = self.DEFAULTPENSIZE
        self.falseEraser = False
        self.activeButton = self.brush
        self.canvas.bind('<B1-MOTION>')
        
if __name__ == "__main__":
    Paint()