import sqlite3
import pandas as pd


def execute_query(query):
    connection = sqlite3.connect('data/games.db')

    df = pd.read_sql_query(query, connection)

    connection.close()

    return df


