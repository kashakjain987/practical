import os
from datetime import datetime
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns


class ExpenseTracker:
    """
    A Smart Expense Tracker Application integrating OOP, Control Structures,
    NumPy, Pandas, Matplotlib, and Seaborn.
    """

    VALID_CATEGORIES = ["Food", "Transport", "Utilities", "Entertainment", "Shopping", "Health", "Other"]

    def __init__(self, filename="expenses.csv"):
        self.filename = filename
        self.df = self._load_or_create_dataset()

    def _load_or_create_dataset(self):
        """Loads existing CSV data or creates a sample dataset if the file does not exist."""
        if not os.path.exists(self.filename):
            print(f"[INFO] '{self.filename}' not found. Creating a sample dataset...")
            sample_data = [
                ["2026-01-05", 450.00, "Food", "Grocery shopping"],
                ["2026-01-12", 120.00, "Transport", "Metro pass recharge"],
                ["2026-01-20", 1500.00, "Utilities", "Electricity bill"],
                ["2026-01-28", 600.00, "Entertainment", "Movie and dinner"],
                ["2026-02-03", 320.00, "Food", "Lunch with friends"],
                ["2026-02-10", 800.00, "Shopping", "New headphones"],
                ["2026-02-15", 250.00, "Transport", "Cab fare"],
                ["2026-02-22", 1450.00, "Utilities", "Internet and water bill"],
                ["2026-03-04", 500.00, "Health", "Pharmacy medicines"],
                ["2026-03-11", 390.00, "Food", "Weekly vegetables"],
                ["2026-03-18", 950.00, "Entertainment", "Concert ticket"],
                ["2026-03-25", 1100.00, "Shopping", "Running shoes"],
            ]
            df = pd.DataFrame(sample_data, columns=["Date", "Amount", "Category", "Description"])
            df.to_csv(self.filename, index=False)
            return self._clean_data(df)

        try:
            df = pd.read_csv(self.filename)
            return self._clean_data(df)
        except Exception as e:
            print(f"[ERROR] Failed to read '{self.filename}': {e}. Starting with an empty dataset.")
            return pd.DataFrame(columns=["Date", "Amount", "Category", "Description"])

    def _clean_data(self, df):
        """Cleans and standardizes the dataset using Pandas."""
        if df.empty:
            return pd.DataFrame(columns=["Date", "Amount", "Category", "Description"])

        required_cols = ["Date", "Amount", "Category", "Description"]
        for col in required_cols:
            if col not in df.columns:
                df[col] = np.nan

        df = df[required_cols].copy()
        df["Date"] = pd.to_datetime(df["Date"], errors="coerce")
        df["Amount"] = pd.to_numeric(df["Amount"], errors="coerce")
        df["Category"] = df["Category"].fillna("Other").astype(str).str.strip().str.title()
        df["Description"] = df["Description"].fillna("No description").astype(str).str.strip()

        # Drop rows with invalid dates or non-positive amounts
        df = df.dropna(subset=["Date", "Amount"])
        df = df[df["Amount"] > 0]
        df = df.sort_values(by="Date").reset_index(drop=True)
        return df

    def save_data(self):
        """Saves the current DataFrame back to the CSV file."""
        save_df = self.df.copy()
        if not save_df.empty:
            save_df["Date"] = save_df["Date"].dt.strftime("%Y-%m-%d")
        save_df.to_csv(self.filename, index=False)

    def add_expense(self, date, amount, category, description):
        """Logs a new validated expense into the dataset."""
        try:
            parsed_date = pd.to_datetime(date, format="%Y-%m-%d")
            amount = float(amount)
            category = category.strip().title()
            description = description.strip() if description.strip() else "No description"

            if amount <= 0:
                print("[ERROR] Amount must be a positive number.")
                return False

            if category not in self.VALID_CATEGORIES:
                print(f"[ERROR] Invalid category. Choose from: {', '.join(self.VALID_CATEGORIES)}")
                return False

            new_row = pd.DataFrame([{
                "Date": parsed_date,
                "Amount": amount,
                "Category": category,
                "Description": description
            }])

            self.df = pd.concat([self.df, new_row], ignore_index=True)
            self.df = self.df.sort_values(by="Date").reset_index(drop=True)
            self.save_data()
            print("[SUCCESS] Expense added and saved successfully!")
            return True

        except ValueError:
            print("[ERROR] Invalid date format (use YYYY-MM-DD) or invalid amount.")
            return False

    def get_summary(self):
        """Provides a summary of total, average, min, max, and category-wise expenses using NumPy."""
        if self.df.empty:
            print("\n[INFO] No expense records available to summarize.")
            return None

        amounts = self.df["Amount"].to_numpy(dtype=float)
        total_expense = np.sum(amounts)
        avg_expense = np.mean(amounts)
        max_expense = np.max(amounts)
        min_expense = np.min(amounts)

        
        print("              EXPENSE SUMMARY")
       
        print(f"Total Records      : {len(amounts)}")
        print(f"Total Spending     : {total_expense:.2f}")
        print(f"Average Spending   : {avg_expense:.2f}")
        print(f"Highest Expense    : {max_expense:.2f}")
        print(f"Lowest Expense     : {min_expense:.2f}")

        print("\nCategory-Wise Breakdown (with Spending %):")
        category_totals = self.df.groupby("Category")["Amount"].sum().sort_values(ascending=False)
        for cat, val in category_totals.items():
            pct = (val / total_expense) * 100
            print(f"  - {cat:<15}: {val:>10.2f} ({pct:.1f}%)")
        

        return {
            "total": total_expense,
            "average": avg_expense,
            "max": max_expense,
            "min": min_expense,
            "by_category": category_totals
        }

    def filter_expenses(self, condition):
        """
        Filters expenses by category, date range, or amount.
        condition: dict supporting keys:
            - 'category': str
            - 'start_date': 'YYYY-MM-DD'
            - 'end_date': 'YYYY-MM-DD'
            - 'min_amount': float
            - 'max_amount': float
        """
        if self.df.empty:
            print("\n[INFO] Dataset is empty. Nothing to filter.")
            return pd.DataFrame()

        filtered = self.df.copy()

        if condition.get("category"):
            cat = condition["category"].strip().title()
            filtered = filtered[filtered["Category"] == cat]

        if condition.get("start_date"):
            start = pd.to_datetime(condition["start_date"], errors="coerce")
            if pd.notna(start):
                filtered = filtered[filtered["Date"] >= start]

        if condition.get("end_date"):
            end = pd.to_datetime(condition["end_date"], errors="coerce")
            if pd.notna(end):
                filtered = filtered[filtered["Date"] <= end]

        if condition.get("min_amount") is not None:
            filtered = filtered[filtered["Amount"] >= float(condition["min_amount"])]

        if condition.get("max_amount") is not None:
            filtered = filtered[filtered["Amount"] <= float(condition["max_amount"])]

        return filtered

    def generate_report(self):
        """Outputs a detailed summary report with key metrics including monthly averages."""
        if self.df.empty:
            print("\n[INFO] No data available to generate a report.")
            return

        summary = self.get_summary()
        temp_df = self.df.copy()
        temp_df["Month"] = temp_df["Date"].dt.to_period("M").astype(str)

        monthly_totals = temp_df.groupby("Month")["Amount"].sum()
        monthly_avg = np.mean(monthly_totals.to_numpy(dtype=float))
        top_category = summary["by_category"].idxmax()
        top_category_amount = summary["by_category"].max()
        top_month = monthly_totals.idxmax()
        top_month_amount = monthly_totals.max()

       
        print("           DETAILED FINANCIAL REPORT")
        print("=" * 50)
        print(f"Monthly Average Spending : {monthly_avg:.2f}")
        print(f"Top Spending Category    : {top_category} ({top_category_amount:.2f})")
        print(f"Top Spending Month       : {top_month} ({top_month_amount:.2f})")
        print("\nMonthly Spending Trend:")
        for month, total in monthly_totals.items():
            print(f"  - {month}: {total:.2f}")
    

    def visualize_expenses(self):
        """Creates Bar, Line, Pie, and Histogram charts using Matplotlib & Seaborn."""
        if self.df.empty:
            print("\n[INFO] No data available to visualize.")
            return

        sns.set_theme(style="whitegrid")
        fig, axes = plt.subplots(2, 2, figsize=(14, 10))
        fig.suptitle("Smart Expense Tracker - Visual Analytics", fontsize=16, fontweight="bold")

        # 1. Bar Chart: Total expenses by category
        category_totals = self.df.groupby("Category")["Amount"].sum().sort_values(ascending=False)
        sns.barplot(
            x=category_totals.index,
            y=category_totals.values,
            hue=category_totals.index,
            palette="viridis",
            legend=False,
            ax=axes[0, 0]
        )
        axes[0, 0].set_title("Total Expenses by Category", fontsize=12, fontweight="bold")
        axes[0, 0].set_xlabel("Category")
        axes[0, 0].set_ylabel("Total Amount")
        axes[0, 0].tick_params(axis="x", rotation=30)

        # 2. Line Graph: Spending trends over time
        daily_totals = self.df.groupby("Date")["Amount"].sum().reset_index()
        sns.lineplot(
            data=daily_totals,
            x="Date",
            y="Amount",
            marker="o",
            color="tab:blue",
            linewidth=2,
            ax=axes[0, 1]
        )
        axes[0, 1].set_title("Spending Trends Over Time", fontsize=12, fontweight="bold")
        axes[0, 1].set_xlabel("Date")
        axes[0, 1].set_ylabel("Amount Spent")
        axes[0, 1].tick_params(axis="x", rotation=30)

        # 3. Pie Chart: Proportional spending distribution by category
        axes[1, 0].pie(
            category_totals.values,
            labels=category_totals.index,
            autopct="%1.1f%%",
            startangle=140,
            colors=sns.color_palette("pastel", len(category_totals))
        )
        axes[1, 0].set_title("Proportional Spending Distribution", fontsize=12, fontweight="bold")

        # 4. Histogram: Frequency of expense amounts
        sns.histplot(
            data=self.df,
            x="Amount",
            bins=10,
            kde=True,
            color="tab:orange",
            ax=axes[1, 1]
        )
        axes[1, 1].set_title("Frequency Distribution of Expense Amounts", fontsize=12, fontweight="bold")
        axes[1, 1].set_xlabel("Expense Amount")
        axes[1, 1].set_ylabel("Frequency")

        plt.tight_layout(rect=[0, 0, 1, 0.95])
        plt.show()


# ---------------- Helper Input Validation Functions ---------------- #

def get_valid_date(prompt="Enter date (YYYY-MM-DD): "):
    """Validates date input using a loop and control structures."""
    while True:
        date_str = input(prompt).strip()
        try:
            datetime.strptime(date_str, "%Y-%m-%d")
            return date_str
        except ValueError:
            print("[ERROR] Invalid format. Please enter date as YYYY-MM-DD.")


def get_valid_amount(prompt="Enter amount: "):
    """Validates that amount is a positive float."""
    while True:
        try:
            amount = float(input(prompt).strip())
            if amount <= 0:
                print("[ERROR] Amount must be greater than 0.")
                continue
            return amount
        except ValueError:
            print("[ERROR] Invalid input. Please enter a valid number.")


def get_valid_category(categories):
    """Validates category selection against allowed categories array."""
    print(f"Available Categories: {', '.join(categories)}")
    while True:
        cat = input("Enter category: ").strip().title()
        if cat in categories:
            return cat
        print(f"[ERROR] Invalid category. Choose from: {', '.join(categories)}")


# ---------------- Main Menu-Driven Application ---------------- #

def main():
    tracker = ExpenseTracker("expenses.csv")

    while True:
        print("\n SMART EXPENSE TRACKER ")
        print("1. Add New Expense")
        print("2. View All Expenses")
        print("3. View Expense Summary")
        print("4. Filter Expenses")
        print("5. Generate Detailed Report")
        print("6. Visualize Spending (Charts)")
        print("7. Exit")
      

        choice = input("Enter your choice (1-7): ").strip()

        if choice == "1":
            date = get_valid_date()
            amount = get_valid_amount()
            category = get_valid_category(ExpenseTracker.VALID_CATEGORIES)
            description = input("Enter description: ").strip()
            tracker.add_expense(date, amount, category, description)

        elif choice == "2":
            if tracker.df.empty:
                print("\n[INFO] No expenses recorded yet.")
            else:
                display_df = tracker.df.copy()
                display_df["Date"] = display_df["Date"].dt.strftime("%Y-%m-%d")
                print("\n--- All Expenses ---")
                print(display_df.to_string(index=False))

        elif choice == "3":
            tracker.get_summary()

        elif choice == "4":
            print("\nFilter by: (a) Category  (b) Date Range  (c) Amount Range")
            sub_choice = input("Choose filter option (a/b/c): ").strip().lower()
            condition = {}

            if sub_choice == "a":
                condition["category"] = get_valid_category(ExpenseTracker.VALID_CATEGORIES)
            elif sub_choice == "b":
                condition["start_date"] = get_valid_date("Start date (YYYY-MM-DD): ")
                condition["end_date"] = get_valid_date("End date (YYYY-MM-DD): ")
            elif sub_choice == "c":
                condition["min_amount"] = get_valid_amount("Minimum amount: ")
                condition["max_amount"] = get_valid_amount("Maximum amount: ")
            else:
                print("[ERROR] Invalid filter option.")
                continue

            results = tracker.filter_expenses(condition)
            if results.empty:
                print("\n[INFO] No expenses matched your filter.")
            else:
                results = results.copy()
                results["Date"] = results["Date"].dt.strftime("%Y-%m-%d")
                print("\n--- Filtered Expenses ---")
                print(results.to_string(index=False))

        elif choice == "5":
            tracker.generate_report()

        elif choice == "6":
            tracker.visualize_expenses()

        elif choice == "7":
            print("Exiting Smart Expense Tracker. Goodbye!")
            break

        else:
            print("[ERROR] Invalid choice. Please enter a number between 1 and 7.")


if __name__ == "__main__":
    main()