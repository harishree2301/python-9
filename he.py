import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from datetime import datetime


class Bookstore:
    def __init__(self):
        self.inventory = pd.DataFrame(columns=["Title", "Author", "Genre", "Price", "Quantity"])
        self.sales = pd.DataFrame(columns=["Date", "Title", "Quantity Sold", "Total Revenue"])

    def add_book(self, title, author, genre, price, quantity):
        if price <= 0 or quantity <= 0:
            print("Price and quantity must be positive.")
            return

        new_book = {
            "Title": title,
            "Author": author,
            "Genre": genre,
            "Price": price,
            "Quantity": quantity
        }

        self.inventory = pd.concat([self.inventory, pd.DataFrame([new_book])], ignore_index=True)
        print("Book added successfully.")

    def update_inventory(self, title, quantity):
        if quantity < 0:
            print("Quantity must be non-negative.")
            return

        if title in self.inventory["Title"].values:
            self.inventory.loc[self.inventory["Title"] == title, "Quantity"] = quantity
            print("Inventory updated.")
        else:
            print("Book not found.")

    def record_sale(self, title, quantity):
        if quantity <= 0:
            print("Quantity must be positive.")
            return

        if title not in self.inventory["Title"].values:
            print("Book not found.")
            return

        stock = self.inventory.loc[self.inventory["Title"] == title, "Quantity"].values[0]
        price = self.inventory.loc[self.inventory["Title"] == title, "Price"].values[0]

        if quantity > stock:
            print("Insufficient stock.")
            return

        self.inventory.loc[self.inventory["Title"] == title, "Quantity"] -= quantity

        sale = {
            "Date": datetime.now().strftime("%Y-%m-%d"),
            "Title": title,
            "Quantity Sold": quantity,
            "Total Revenue": price * quantity
        }

        self.sales = pd.concat([self.sales, pd.DataFrame([sale])], ignore_index=True)
        print("Sale recorded.")

    def load_data(self):
        try:
            self.inventory = pd.read_csv("inventory.csv")
            self.sales = pd.read_csv("sales.csv")
            print("Data loaded successfully.")
        except FileNotFoundError:
            print("CSV files not found.")

    def save_data(self):
        self.inventory.to_csv("inventory.csv", index=False)
        self.sales.to_csv("sales.csv", index=False)
        print("Data saved successfully.")

    def generate_report(self):
        total_revenue = np.sum(self.sales["Total Revenue"])
        best_seller = self.sales.groupby("Title")["Quantity Sold"].sum().idxmax()

        print("\n----- SALES REPORT -----")
        print("Total Revenue:", total_revenue)
        print("Best Selling Book:", best_seller)

    def visualize(self):
        if self.sales.empty:
            print("No sales data available.")
            return

        merged = self.sales.merge(self.inventory, on="Title", how="left")

       
        plt.figure()
        merged.groupby("Genre")["Quantity Sold"].sum().plot(kind="bar")
        plt.title("Total Sales by Genre")
        plt.xlabel("Genre")
        plt.ylabel("Quantity Sold")
        plt.show()

        plt.figure()
        daily_sales = merged.groupby("Date")["Total Revenue"].sum()
        daily_sales.plot()
        plt.title("Daily Revenue Trend")
        plt.xlabel("Date")
        plt.ylabel("Revenue")
        plt.show()

      
        plt.figure()
        merged.groupby("Genre")["Total Revenue"].sum().plot(kind="pie", autopct="%1.1f%%")
        plt.title("Revenue Share by Genre")
        plt.ylabel("")
        plt.show()

 
        plt.figure()
        heatmap_data = merged[["Price", "Quantity Sold"]].corr()
        sns.heatmap(heatmap_data, annot=True)
        plt.title("Correlation Heatmap")
        plt.show()

def main():
    store = Bookstore()

    while True:
        print("\n--- BOOKSTORE SYSTEM ---")
        print("1. Add Book")
        print("2. Update Inventory")
        print("3. Record Sale")
        print("4. Load Data")
        print("5. Save Data")
        print("6. Sales Report")
        print("7. Visualize Data")
        print("8. Exit")

        choice = input("Enter choice: ")

        if choice == "1":
            store.add_book(
                input("Title: "),
                input("Author: "),
                input("Genre: "),
                float(input("Price: ")),
                int(input("Quantity: "))
            )

        elif choice == "2":
            store.update_inventory(
                input("Title: "),
                int(input("New Quantity: "))
            )

        elif choice == "3":
            store.record_sale(
                input("Title: "),
                int(input("Quantity Sold: "))
            )

        elif choice == "4":
            store.load_data()

        elif choice == "5":
            store.save_data()

        elif choice == "6":
            store.generate_report()

        elif choice == "7":
            store.visualize()

        elif choice == "8":
            print("Exiting system.")
            break

        else:
            print("Invalid choice.")


if __name__ == "__main__":
    main()