import tkinter as tk
from tkinter import ttk
from tkinter.messagebox import showinfo
from RunData import RunData
from matplotlib.figure import Figure 
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg

class Statistics(RunData) : #inherits history
    def __init__(self, root, height, width):
        # Create Treeview with headings
        self.mean = tk.Label(root, height=height, width=width, text='Mean = 100', anchor='nw')
        
        # the figure that will contain the plot 
        fig = Figure(figsize = (5, 5), dpi = 100)
        # adding the subplot 
        plot1 = fig.add_subplot(111) 
        # plotting the graph 
        plot1.plot(self.display_graphs()[0]) 
    
        # creating the Tkinter canvas 
        # containing the Matplotlib figure 
        canvas = FigureCanvasTkAgg(fig, master = root)   
        canvas.draw() 
        # placing the canvas on the Tkinter window 
        canvas.get_tk_widget().pack()
        self.mean.pack()

    def display_graphs(self):
        import matplotlib.pyplot as plt
        data = self.get_data()
        
        time = []
        memory = []
        for entry in data:
            time.append(entry[2])
            memory.append(entry[3])

        return time, memory

    def fill(self):
        data = self.get_data()
        self.add_data(data, self.mean)
        return self.mean 

