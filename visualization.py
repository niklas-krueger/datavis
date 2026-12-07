import matplotlib.pyplot as plt
from analysis import execute_query

query = """
SELECT
    Genre,
    SUM(Global_Sales) AS Total_Sales
FROM games
GROUP BY Genre
ORDER BY Total_Sales DESC;
"""

df = execute_query(query)

plt.figure(figsize=(10, 6))

plt.bar(df["Genre"], df["Total_Sales"])

plt.title("Video Game Sales by Genre")
plt.xlabel("Genre")
plt.ylabel("Global Sales (Millions)")

plt.xticks(rotation=45)

plt.tight_layout()
plt.savefig("genre_sales.png", dpi=300)