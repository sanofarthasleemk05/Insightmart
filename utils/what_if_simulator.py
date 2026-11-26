
import pandas as pd


def simulate_discount(df, new_discount):

    # Copy dataset to avoid changing original data
    simulated_df = df.copy()

    # Calculate current profit
    current_profit = simulated_df["Profit"].sum()

    # Calculate simulated profit
    # Assumption: profit changes by the same amount
    # as the change in discount for each sale.
    discount_difference = (
        simulated_df["Discount"] - new_discount
    )

    simulated_df["Simulated Profit"] = (
        simulated_df["Profit"]
        + simulated_df["Sales"] * discount_difference
    )

    simulated_profit = simulated_df["Simulated Profit"].sum()

    profit_difference = simulated_profit - current_profit

    return {
        "current_profit": current_profit,
        "simulated_profit": simulated_profit,
        "profit_difference": profit_difference
    }
