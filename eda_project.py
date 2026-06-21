import pandas as pd
import random

categories = [
    "Furniture",
    "Office Supplies",
    "Technology"
]

regions = [
    "North",
    "South",
    "East",
    "West"
]

data = []

for i in range(1,201):

    row = {

        "Order ID": i,

        "Sales":
        round(
            random.uniform(
                100,
                5000
            ),
            2
        ),

        "Profit":
        round(
            random.uniform(
                -500,
                1500
            ),
            2
        ),

        "Discount":
        round(
            random.uniform(
                0,
                0.5
            ),
            2
        ),

        "Quantity":
        random.randint(
            1,
            10
        ),

        "Category":
        random.choice(
            categories
        ),

        "Region":
        random.choice(
            regions
        )
    }

    data.append(
        row
    )

df = pd.DataFrame(
    data
)

df.to_csv(
    "superstore_200_records.csv",
    index=False
)

print(
"CSV Generated Successfully"
)