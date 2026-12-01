#CodeProfiles
#main
#Python 3.11

import App
import sqlite3 as sql

def main():
    if __name__ == '__main__':
        #NO TABLES
        App.App()
        
main()

'''
    conn = sql.connect('CodeProfiles.db')
    cursor = sql.Cursor(conn)
    cursor.execute("DROP TABLE test_table;")
    cursor.execute("CREATE TABLE test_table (id);")
    cursor.execute("INSERT INTO test_table (id) VALUES (1);")
    cursor.execute("INSERT INTO test_table (id) VALUES (2)")
    #print(cursor.execute("SELECT * FROM sqlite_master WHERE type='table';").fetchall())
    conn.commit()
'''