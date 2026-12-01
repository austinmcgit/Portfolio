import tkinter as tk
from tkinter import ttk
from tkinter.messagebox import showinfo
from RunData import RunData
from CodeProfilesDAO import CodeProfilesDAO
from Toolbar import Toolbar

class Source(RunData):
    def __init__(self, root, height, width):
        # Create Editor with text
        text=self.get_data()[0][0]
        format_text = text.replace(r'\n', '\n')
        self.editor = tk.Text(root, height=height, width=width)
        self.editor.insert(tk.END, format_text)

        #add a frame with matplotlib
        self.editor.pack()

    def fill(self):
        data = self.get_data()
        self.add_data(data, self.editor)
        return self.editor
