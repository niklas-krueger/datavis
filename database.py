import pandas as pd
import sqlite3


#read csv file
df = pd.read_csv('./data/games.csv')

#connect to database
connection = sqlite3.connect('./data/games.db')

df.to_sql('games', connection, if_exists='replace', index=False)

connection.close()

print ("Data inserted into the database successfully.")
