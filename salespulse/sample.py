"""Deterministic synthetic retail data for the public workspace."""
from dataclasses import dataclass
import random


@dataclass(frozen=True)
class SampleFile:
    name: str
    content: bytes

    def getvalue(self):
        return self.content


def sample_file():
    rng = random.Random(42)
    rows = ["Order ID,Date,Region,Category,Revenue,Profit,Quantity"]
    for i in range(240):
        region = rng.choice(["North", "South", "East", "West"])
        category = rng.choice(["Accessories", "Furniture", "Electronics"])
        quantity = rng.randint(1, 5)
        revenue = round(quantity * rng.uniform(35, 180), 2)
        profit = round(revenue * rng.uniform(.08, .32), 2)
        rows.append(f"SP{i+1:04d},2025-{i//20+1:02d}-{i%20+1:02d},{region},{category},{revenue},{profit},{quantity}")
    return SampleFile("Synthetic retail sample.csv", ("\n".join(rows) + "\n").encode())
