import matplotlib.pyplot as plt
from analysis import (get_sales_by_genre, get_sales_by_year, get_top_games)


#sales by genre
df = get_sales_by_genre()

plt.figure(figsize=(10, 6))

plt.bar(df["Genre"], df["Total_Sales"])

plt.title("Video Game Sales by Genre")
plt.xlabel("Genre")
plt.ylabel("Global Sales (Millions)")

plt.xticks(rotation=45)

plt.tight_layout()
plt.savefig("genre_sales.png", dpi=300)

#sales by year
df = get_sales_by_year()


plt.figure(figsize=(12, 6))

plt.plot(
    df["Year"],
    df["Total_Sales"],
    marker="o",
    linewidth=2
)

plt.title("Video Game Sales Over Time")
plt.xlabel("Year")
plt.ylabel("Global Sales (Millions)")
plt.grid(True, alpha=0.3)

plt.tight_layout()
plt.savefig("sales_over_time.png", dpi=300)
plt.close()

#top games
df = get_top_games()

plt.figure(figsize=(11, 7))

plt.barh(
    df["Name"],
    df["Global_Sales"]
)

plt.title("Top 10 Best-Selling Video Games")
plt.xlabel("Global Sales (Millions)")
plt.ylabel("Game")


plt.gca().axes.set_yinverted(True)

plt.tight_layout()
plt.savefig("top_10_games.png", dpi=300)
plt.close()