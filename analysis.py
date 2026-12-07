import sqlite3
import pandas as pd

def get_sales_by_genre():
    query = """
    SELECT
        Genre,
        SUM(Global_Sales) AS Total_Sales
    FROM games
    GROUP BY Genre
    ORDER BY Total_Sales DESC;
    """
    return execute_query(query)

def get_sales_by_year():
    query = """
    SELECT
        CAST(Year AS INTEGER) AS Year,
        SUM(Global_Sales) AS Total_Sales
    FROM games
    WHERE Year IS NOT NULL
    GROUP BY CAST(Year AS INTEGER)
    ORDER BY Year;
    """

    return execute_query(query)

def get_top_games():
    query = """
    SELECT
        Name,
        Platform,
        Year,
        Global_Sales
    FROM games
    WHERE Global_Sales IS NOT NULL
    ORDER BY Global_Sales DESC
    LIMIT 10;
    """

    return execute_query(query)

def execute_query(query):
    connection = sqlite3.connect('data/games.db')

    df = pd.read_sql_query(query, connection)

    connection.close()

    return df


