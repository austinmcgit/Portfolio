"""
File to send Pandas DataFrames to a SQL DB.
Author: Austin McCarson
"""

import sqlite3
import pandas as pd

#create connection for sql
def create_connection(conn_name='default'):
    conn = sqlite3.connect(conn_name)
    cursor = conn.cursor()

    return conn, cursor

def close_connection(conn):
    conn.close()

#uploads sql table to pandas
#download sql db with pd.read_sql(query or table)
def db_to_df(db, conn, cursor):
    df = pd.read_sql_query(f'SELECT * FROM {db}', conn)
    df = df.drop('index', axis=1)
    
    return df

#send pd df to sql db
#upload df with to_sql(table, con, if_exists)
def df_to_db(df, name, conn, if_exists='fail'):
    df.to_sql(name=name, con=conn, if_exists=if_exists)

#Use native sql and temporary table to update permanent table
# def update_data(df, table, match):
#     import numpy as np

#     df.index = table.index

#     print(table.iloc[:,-3:])
#     same_rows = (df.iloc[:, :-3]==table.iloc[:, :-3]).all(axis=1)
#     print(table.loc[[index for index, value in enumerate(same_rows) if value], table.columns[-3:]])
#     print(df.iloc[:, -3:])
#     # print(same_rows)
#     # print([(index,value) for index, value in enumerate(same_rows) if value])
    
#     #create function to return indices where two rows are the same
#     table.loc[[index for index, value in enumerate(same_rows) if value],
#             table.columns[-3:]] += df.iloc[:, -3:]
#     print(table)   

#     return table
