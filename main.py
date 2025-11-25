import sqlite3
 
 database = 'mydatabase.sqlite'
conn = sqlite3.connect(database)
print("Opened database successfully")
import pandas as pd
table = pd.read_sql_query("SELECT * FROM sq
                          WHERE sr_no=1;""", conn)
                          
print(table)
matches = pd.read_sql(
    FROM sq;""", conn)
matches.info()