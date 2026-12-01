#CodeProfilesGUI
#GUI Object
#Python 3.11

import tkinter
from tkinter import Menu, Tk, Scrollbar, Button, Label, RIGHT, Y, BOTTOM
from tkinter import ttk
from Toolbar import Toolbar
from Workspace import Workspace
from Storage import Storage

class App():
    def __init__(self, master=None, height=700, width=1000) -> None:
        super().__init__()
        root = Tk()
        root.title('Performance')
        root.geometry(f'{width}x{height}')

        #Toolbar
        menu = Toolbar(root).get_menu()
        root.config(menu=menu)

        #Notebook
        Workspace(root, height=height, width=int(width*.8)).get()
        #Database TreeView
        Storage(root, height=height, width=int(width*.2)).get()

        #scrollbar
        scrollbar = Scrollbar(root)
        scrollbar.pack(side=RIGHT, fill=Y)

        #exit button
        Button(root, text="Quit", command=root.destroy).pack(side=BOTTOM)
        Label(root, text="Hello World!").pack(side=BOTTOM)

        root.mainloop()

        '''
        # Create a new window
        new_window = Toplevel(root)
        new_window.title("New Window")

        # Create a button in the main window to open the new window
        open_button = Button(root, text="Open New Window", command=new_window.deiconify)

        # Create a button in the new window to close it
        close_button = Button(new_window, text="Close Window", command=new_window.destroy)
        '''

