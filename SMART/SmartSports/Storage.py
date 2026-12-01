import tkinter as tk
from tkinter import ttk
from CodeProfilesDAO import CodeProfilesDAO

class Storage():
    def __init__(self, root, height, width):
        column = 'Profiles'

        # Create Treeview with headings
        self.tree = ttk.Treeview(root, columns=column, show='headings', height=height)

        self.tree.column(column, width=width)
        self.tree.heading(column, text='Profiles')

        self.tree.pack(side='left', pady=10, padx=4, expand=True, anchor='w')

    def add_data(self, data):
        # Add data to the Treeview
        for entry in data:
            self.tree.insert('', tk.END, values=entry[1])

    def fill(self):
        structure = CodeProfilesDAO().get_structure()
        self.add_data(structure)

    def get(self):
        self.fill()
        return self.tree
