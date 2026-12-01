# Code for ETL operations on Country-GDP data

# Importing the required libraries
import requests
import pandas as pd 
import sqlite3 as sql
from numpy import dot
from datetime import datetime
from bs4 import BeautifulSoup as bs4

def log_progress(message):
    ''' This function logs the mentioned message of a given stage of the
    code execution to a log file. Function returns nothing'''
    with open('code_log.txt', 'a') as log:
        log.write(f"{datetime.now()} : {message}\n")

def extract(url, table_attribs):
    ''' This function extracts the required
    information from the website and save it to a data frame. The
    function returns the data frame for further processing. '''
    html = requests.get(url).text
    soup = bs4(html, "html.parser")
    table = soup.find('table')
    table_rows = table.find_all('tr')

    l = []
    for tr in table_rows[1:]:
        td = tr.find_all('td')
        row = [tr.text.replace('\n', '') for tr in td]
        l.append(row)
    df = pd.DataFrame(l, columns=table_attribs)
    df[table_attribs[-1]] = df[table_attribs[-1]].apply(float)

    return df

def transform(df, csv_path):
    ''' This function accesses the CSV file for exchange rate
    information, and adds three columns to the data frame, each
    containing the transformed version of Market Cap column to
    respective currencies '''
    with open(csv_path, 'r') as csv:
        split_csv = csv.read().split('\n')[1:-1]
        exchange = dict(map(lambda x: x.split(','), split_csv))
    
    df.rename(columns={'Market cap (US$ Billion)':'MC_USD_Billion'}, inplace=True)

    for currency, rate in exchange.items():
        df[f'MC_{currency}_Billion'] = dot(df['MC_USD_Billion'], float(rate))
    
    return df

def load_to_csv(df, output_path):
    '''This function saves the final data frame as a CSV file in
    the provided path. Function returns nothing.'''
    df.to_csv(output_path)

def load_to_db(df, sql_connection, table_name):
    ''' This function saves the final data frame to a database
    table with the provided name. Function returns nothing.'''
    df.to_sql(name=table_name, con=sql_connection, if_exists='replace')

def run_query(query_statement, sql_connection):
    ''' This function runs the query on the database table and
    prints the output on the terminal. Function returns nothing. '''
    print(pd.read_sql(query_statement, sql_connection))


''' Here, you define the required entities and call the relevant
functions in the correct order to complete the project. Note that this
portion is not inside any function.'''
log_progress("log_progress completed")

url = "https://web.archive.org/web/20230908091635/https://en.wikipedia.org/wiki/List_of_largest_banks"
table_attribs = ['Rank', 'Name', 'Market cap (US$ Billion)']
df = extract(url, table_attribs)
log_progress("extract completed")

df = transform(df, 'exchange_rate.csv')
log_progress("transform completed")

load_to_csv(df, 'Worlds_Biggest_Banks.csv')
log_progress("load_to_csv completed")

sql_connection = sql.connect('Banks.db')
load_to_db(df, sql_connection, 'Largest_banks')
log_progress("load_to_db completed")

run_query("SELECT * FROM Largest_banks", sql_connection)
run_query("SELECT AVG(MC_GBP_Billion) FROM Largest_banks", sql_connection)
run_query("SELECT Name from Largest_banks LIMIT 5", sql_connection)
log_progress("run_query completed")
