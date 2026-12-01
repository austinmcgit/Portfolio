import tkinter as tk
from tkinter import ttk
from tkinter.messagebox import showinfo
from CodeProfilesDAO import CodeProfilesDAO
from RunData import RunData

class History(RunData):
    def __init__(self, root, height, width):
        # Define columns
        columns = ('signature', 'status', 'time', 'bytes', 'language')
        col_width = int(width/5)

        # Create Treeview with headings
        self.tree = ttk.Treeview(root, columns=columns, show='headings', height=height)

        self.tree.column('signature', width=col_width)
        self.tree.heading('signature', text='Signature')

        self.tree.column('status', width=col_width)
        self.tree.heading('status', text='Status')

        self.tree.column('time', width=col_width)
        self.tree.heading('time', text='Time')

        self.tree.column('bytes', width=col_width)
        self.tree.heading('bytes', text='Bytes')

        self.tree.column('language', width=col_width)
        self.tree.heading('language', text='Language')

        self.tree.pack()

    def fill(self):
        data = self.get_signature(data=self.get_data())
        self.add_data(data, self.tree)
        return self.tree

    def get_signature(self, data: list[str]):
        data = list(map(lambda entry:
                    list(map(lambda source:
                        source.split(sep='):')[0]+')' if type(source) == str and 'def' in source else source,
                        entry)), data))
        return data