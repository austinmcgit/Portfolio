import tkinter as tk
from tkinter import ttk
from tkinter.messagebox import showinfo
from CodeProfilesDAO import CodeProfilesDAO

class RunData():
    def __init__(self, root, height, width):
        pass

    def get_data(self):
        # Generate sample data
        table = "test_function"
        fields = "*"
        data = CodeProfilesDAO().execute(f'SELECT {fields} FROM {table};')
        return data

    def get_signature(self, entry: str):
        return entry.split(sep='):')[0]+')'
    
    def get_function(self, entry:str):
        return entry.split(sep=' ')[1]
    
    def get_source(self, entry:str):
        return entry

    def add_data(self, data, tree):
        # Add data to the Treeview
        try:
            for entry in data:
                tree.insert('', tk.END, values=entry)
        except:
            pass

    '''
    def get(self):
        data = self.get_data()
        self.add_data(data, self.tree)
        return self.tree
    '''
    
    '''
    def alter_table(self, table, fields):
        statement = f'UPDATE {table} SET bytes = status, status = bytes'
        self.execute(statement)
    '''
