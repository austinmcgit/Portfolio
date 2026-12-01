from tkinter import *
from tkinter import ttk
from History import History
from Source import Source
from Statistics import Statistics

class Workspace():
    def __init__(self, root, height=800, width=1200) -> None:
        # Create a self.notebook widget
        self.notebook = ttk.Notebook(root, height=height, width=width)
        self.notebook.pack(side=RIGHT, pady=10, padx=4, expand=True, anchor='e')

        # Create frames for the tabs
        history = Frame(self.notebook, width=width, height=height, bg='white')
        source = Frame(self.notebook, width=width, height=height, bg='white')
        stats = Frame(self.notebook, width=width, height=height, bg='white')

        #Fill frames with data
        History(history, height=height, width=width).fill()
        Source(source, height=height, width=width)
        Statistics(stats, height=height, width=width).fill()

        # Pack Frames into Notebook
        history.pack(fill="both", expand=True, side='right')
        source.pack(fill="both", expand=True, side='right')
        stats.pack(fill="both", expand=True, side='right')

        # Add frames to the self.notebook with tab labels
        self.notebook.add(history, text="Runs")
        self.notebook.add(source, text="Source")
        self.notebook.add(stats, text="Statistics")

    def get(self):
        return self.notebook

