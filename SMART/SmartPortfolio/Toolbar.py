#CodeProfiles
#Toolbar
#Python 3.11

from tkinter import Menu

class Toolbar():
    def __init__(self, root) -> None:
        self.menu = Menu(root)

        # Add menu items (you can customize these)
        #File tab
        file = Menu(self.menu, tearoff=False)
        file.add_command(label="Open")
        file.add_command(label="Save")
        file.add_command(label='Export')
        file.add_separator()
        file.add_command(label="Exit", command=root.quit)

        #Edit tab
        edit = Menu(self.menu, tearoff=False)
        edit.add_command(label="Cut")
        edit.add_command(label="Copy")
        edit.add_command(label="Paste")

        #Settings tab
        settings = Menu(self.menu, tearoff=False)
        settings.add_command(label='Properties',  command=print('open window'))

        #Help tab
        help = Menu(self.menu)
        help.add_command(label='Open', command=print('open'))

        # Add menus to the menu bar
        self.menu.add_cascade(label="File", menu=file)
        self.menu.add_cascade(label="Edit", menu=edit)
        self.menu.add_cascade(label='Settings', menu=settings)
        self.menu.add_cascade(label='Help', menu=help)

    def get_menu(self):
        return self.menu




