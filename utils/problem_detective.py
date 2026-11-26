
import pandas as pd


def detect_business_problems(df):

    problems = []

    # 1. Find loss-making products
    product_profit = (
        df.groupby("Product Name")["Profit"]
        .sum()
        .sort_values()
    )

    loss_products = product_profit[product_profit < 0]

    if len(loss_products) > 0:
        problems.append({
            "Problem": "Loss-making Products",
            "Finding": f"{len(loss_products)} products have negative total profit.",
            "Recommendation": "Investigate product costs, discounts and pricing."
        })

    # 2. Find low-profit category
    category_profit = df.groupby("Category")["Profit"].sum()

    lowest_category = category_profit.idxmin()
    lowest_profit = category_profit.min()

    problems.append({
        "Problem": "Lowest Profit Category",
        "Finding": f"{lowest_category} generates the lowest total profit (${lowest_profit:,.2f}).",
        "Recommendation": "Review category expenses, discounts and product mix."
    })

    # 3. Find lowest-profit region
    region_profit = df.groupby("Region")["Profit"].sum()

    lowest_region = region_profit.idxmin()
    region_value = region_profit.min()

    problems.append({
        "Problem": "Lowest Profit Region",
        "Finding": f"{lowest_region} has the lowest total profit (${region_value:,.2f}).",
        "Recommendation": "Investigate regional sales performance and operating costs."
    })

    # 4. Find high-discount transactions
    high_discount = df[df["Discount"] >= 0.30]

    if len(high_discount) > 0:

        avg_profit = high_discount["Profit"].mean()

        problems.append({
            "Problem": "High Discount Risk",
            "Finding": f"Transactions with discounts of 30% or more have average profit of ${avg_profit:,.2f}.",
            "Recommendation": "Review high-discount transactions and their profitability."
        })

    return pd.DataFrame(problems)
