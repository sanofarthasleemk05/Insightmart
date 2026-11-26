
import pandas as pd
import os

FILE_PATH = "data/impact_tracker.csv"

def save_impact(problem, action, before_profit, after_profit):

    impact = after_profit - before_profit

    new_record = pd.DataFrame([{
        "Problem": problem,
        "Action Taken": action,
        "Before Profit": before_profit,
        "After Profit": after_profit,
        "Profit Impact": impact
    }])

    if os.path.exists(FILE_PATH):
        old_data = pd.read_csv(FILE_PATH)
        updated_data = pd.concat(
            [old_data, new_record],
            ignore_index=True
        )
    else:
        updated_data = new_record

    updated_data.to_csv(FILE_PATH, index=False)

    return impact


def load_impact_history():

    if os.path.exists(FILE_PATH):
        return pd.read_csv(FILE_PATH)

    return pd.DataFrame()
