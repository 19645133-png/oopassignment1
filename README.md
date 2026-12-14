# MiniMart Inventory (OOP Assignment 1)
It is a small, object-oriented software application designed for retail stores. It generates reports on the value of each item, identifies stock that is running low, and calculates the total value of the inventory.

## Files
The project consists of three main files:
1: "product.py", which contains the `Product` class.
2: "inventory.py", which contains the `Inventory` class.
3: "main.py", which serves as the main script.

## How to run
The project requires Python 3.10 or later.
python main.py

## Design decisions
In this project, I organized the program into distinct sections to maintain the code’s integrity and prevent accidental errors, such as the unintended removal or addition of elements. I utilized a dictionary to access products via their respective SKUs; this approach helps prevent incorrect quantity or price entries and ensures a consistent, standardized format for all SKUs.

## Expected results:
The total inventory value has reached 104.70. Coffee and bread products have been classified as having low stock, as their quantities are 5 units lower than those of the other products.

## Outputs
The outputs are incorporated into the program.

## Running the tests (bonus)

Requires `pytest`:

    pip install pytest
    pytest