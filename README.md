# Shopping Bill Calculator

#### Interactive app: [Shopping Bill Calculator](https://aistudio.google.com/app/prompts?state=%7B%22ids%22:%5B%221q2KJTj_Ir511I5MsYWkXKlE-3US8vzhE%22%5D,%22action%22:%22open%22,%22userId%22:%22109835199186530334130%22,%22resourceKeys%22:%7B%7D%7D&usp=sharing)

#### Student: Dhruv Rana

#### Course: COMP 1110, Fall 2026

#### Repository: https://github.com/dhruvRana29/comp1110-shopping-bill-calculator

## Description

The Shopping Bill Calculator is a Python program that helps users calculate the total cost of their shopping. The purpose of this project is to make shopping calculations easier and reduce mistakes when calculating product costs, discounts and taxes manually.

The program contains three products: milk, bread and rice. Milk costs $5, bread costs $3 and rice costs $15. The user enters the quantity of each product they want to purchase. The program accepts whole-number quantities between 0 and 999 and asks the user to enter a valid quantity if the input is incorrect.

If the subtotal is $100 or more, the program applies a discount of 10%. A simulated sales tax of 5% is then applied to the amount after the discount.

After completing the calculations, the program displays an itemized receipt containing product quantities, individual costs, total number of items, subtotal, discount, amount after discount, tax and final amount payable.

## The Files

### project.py

This file contains the main program and three helper functions:

- `calculate_subtotal()` – Adds the individual product costs and returns the subtotal.
- `calculate_discount()` – Calculates a 10% discount if the subtotal is $100 or more. Otherwise, it returns zero.
- `calculate_tax()` – Calculates a simulated sales tax of 5%.
- `main()` – Collects user input, validates quantities, calls the helper functions and displays the final receipt.

### test_project.py

This file contains three tests written using pytest. Each test checks a different helper function. The tests cover normal calculations, empty lists, zero values and different subtotal amounts. The discount test also checks whether the discount is correctly applied when the subtotal is exactly $100.

### requirements.txt

This file contains pytest, which is required to run the automated tests. The main program does not require any external libraries.

## Design Decisions

The program uses separate lists to store product names, prices, quantities and total costs. Lists were chosen because the program contains a small number of products, and their corresponding values can be accessed using the same index.

A for loop is used to collect the quantity of each product. This avoids repeating the same input statements for every product. A while loop is used to handle invalid input and continues asking the user until a valid quantity is entered.

The calculations are divided into three separate functions to make the program easier to understand, test and modify. Each function performs a specific task instead of placing all the calculations inside the main function.

The input and output statements are kept inside the main function so that the helper functions can be tested independently. Monetary values are rounded and displayed to two decimal places to make the receipt easier to read.

## How to Run

Install the requirements:

    pip install -r requirements.txt

Run the program:

    python3 project.py

## How to Run the Tests

    pytest test_project.py

## Known Limitations

The program currently supports only three products with fixed prices. Users cannot add new products or change their prices. Quantities are limited to 999 per product. The discount and simulated tax rates are fixed. The program does not save previous receipts or maintain inventory.

## Individual Contributions

Dhruv Rana is the sole student assigned to this project. His project responsibilities include the three calculation functions, the main function, unit testing, documentation and the interactive web application.

## Sources

- COMP 1110 course materials.
- Week 12: Building a Group Project, Step by Step.
- Google AI Studio for generating the interactive web application based on the Python program.
