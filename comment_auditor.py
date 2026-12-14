#!/usr/bin/env python3
"""
Python CRUD Calculator with History Management.
Provides basic arithmetic operations (add, subtract, multiply, divide)
and stores calculation records (CRUD operations on history).
"""

import sys

class Calculator:
    def __init__(self):
        self.history = []

    def create_calculation(self, op: str, a: float, b: float, result: float) -> dict:
        """Create and store a new calculation record."""
        record = {
            "id": len(self.history) + 1,
            "op": op,
            "a": a,
            "b": b,
            "result": result
        }
        self.history.append(record)
        return record

    def read_history(self) -> list:
        """Retrieve all calculation history records."""
        return self.history

    def update_calculation(self, record_id: int, new_result: float) -> bool:
        """Update a calculation result by ID."""
        for record in self.history:
            if record["id"] == record_id:
                record["result"] = new_result
                return True
        return False

    def delete_calculation(self, record_id: int) -> bool:
        """Delete a calculation record by ID."""
        for i, record in enumerate(self.history):
            if record["id"] == record_id:
                self.history.pop(i)
                return True
        return False

    def add(self, a: float, b: float) -> float:
        res = a + b
        self.create_calculation("add", a, b, res)
        return res

    def subtract(self, a: float, b: float) -> float:
        res = a - b
        self.create_calculation("subtract", a, b, res)
        return res

    def multiply(self, a: float, b: float) -> float:
        res = a * b
        self.create_calculation("multiply", a, b, res)
        return res

    def divide(self, a: float, b: float) -> float:
        if b == 0:
            raise ValueError("Division by zero is not allowed.")
        res = a / b
        self.create_calculation("divide", a, b, res)
        return res


def main():
    calc = Calculator()
    print("========================================")
    print("      PYTHON CRUD CALCULATOR DEMO       ")
    print("========================================")

    # Perform basic calculations
    print(f"Adding 10 + 5 = {calc.add(10, 5)}")
    print(f"Multiplying 7 * 6 = {calc.multiply(7, 6)}")
    print(f"Subtracting 20 - 8 = {calc.subtract(20, 8)}")
    print(f"Dividing 100 / 4 = {calc.divide(100, 4)}")

    # Read history
    print("\n--- Current Calculation History (READ) ---")
    for record in calc.read_history():
        print(f"ID {record['id']}: {record['a']} {record['op']} {record['b']} = {record['result']}")

    # Update history item ID 2
    print("\n--- Updating History Record ID 2 (UPDATE) ---")
    calc.update_calculation(2, 999.0)
    for record in calc.read_history():
        if record["id"] == 2:
            print(f"Updated ID {record['id']} Result: {record['result']}")

    # Delete history item ID 1
    print("\n--- Deleting History Record ID 1 (DELETE) ---")
    calc.delete_calculation(1)
    print(f"Total records remaining: {len(calc.read_history())}")
    for record in calc.read_history():
        print(f"ID {record['id']}: {record['a']} {record['op']} {record['b']} = {record['result']}")


if __name__ == "__main__":
    main()
