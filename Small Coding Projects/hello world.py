# Import the tkinter lib and then import messagebox  
import tkinter as tk
from tkinter import messagebox

# Create a hidden window (REQUIRED TO OPERATE tkinter!!!)
root = tk.Tk()
root.withdraw() 
# root.withdraw hides the main window

# Show a Pop-Up
messagebox.showinfo("Amberlynn says:", "Hello Prim :)")
