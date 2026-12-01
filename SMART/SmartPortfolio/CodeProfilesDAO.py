#CodeProfiles
#DB Object
#Python 3.11

import sqlite3 as sql

class CodeProfilesDAO():

    def __init__(self) -> None:
        self.conn = sql.connect('CodeProfiles.db')
        self.cursor = sql.Cursor(self.conn)

    def execute(self, statement:str):
        rows = self.cursor.execute(statement).fetchall()
        self.conn.commit()
        return rows

    def create_db(self, table, fields):
        statement = f'''CREATE TABLE {table} {fields}'''
        self.execute(statement)

    def store_profile(self, profile):
        fields = '(source, status, time, bytes, language)'
        table = profile.call
        values = tuple(vars(profile).values())[1:]
        statement = f'''INSERT INTO {table} {fields} VALUES {values}'''
        
        def store():
            try:
                self.execute(statement)
            except:
                self.create_db(table, fields)
                store()
                #store() #for a recursive case
        store()

    def get_structure(self):
        statement = f'''SELECT type, name, tbl_name FROM sqlite_master;'''
        structure = self.execute(statement=statement)
        return structure

    def drop(self, table):
        self.execute(f'''DROP TABLE {table}''')

    def __del__(self) -> None:
        self.cursor.close()
        self.conn.close()

cp = CodeProfilesDAO()
#print(cp.execute("PRAGMA table_info(sqlite_master)"))
print(CodeProfilesDAO().get_structure())