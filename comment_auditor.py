"""
CRUD Calculator Core Engine, History Management, and Interactive CLI.
Provides robust arithmetic operations (add, subtract, multiply, divide, power, sqrt),
full CRUD history management (create, read, update, delete), and an automated test suite.
"""

import math
import sys
import unittest
from typing import Any, Dict, List, Optional, Union


class CRUDCalculator:
    """
    A robust Python CRUD calculator with persistent memory and history management.
    """

    def __init__(self) -> None:
        self.history: List[Dict[str, Any]] = []
        self._next_id: int = 1

    # --- CREATE (C) ---
    def calculate(self, operation: str, a: float, b: Optional[float] = None) -> float:
        """
        Executes an arithmetic operation, saves it to history, and returns the result.
        Supported operations: 'add', 'subtract', 'multiply', 'divide', 'power', 'sqrt'
        """
        op = operation.strip().lower()
        result: float

        if op == "add":
            if b is None:
                raise ValueError("Operation 'add' requires two numbers.")
            result = float(a) + float(b)
        elif op == "subtract":
            if b is None:
                raise ValueError("Operation 'subtract' requires two numbers.")
            result = float(a) - float(b)
        elif op == "multiply":
            if b is None:
                raise ValueError("Operation 'multiply' requires two numbers.")
            result = float(a) * float(b)
        elif op == "divide":
            if b is None:
                raise ValueError("Operation 'divide' requires two numbers.")
            if float(b) == 0.0:
                raise ZeroDivisionError("Division by zero is not allowed.")
            result = float(a) / float(b)
        elif op == "power":
            if b is None:
                raise ValueError("Operation 'power' requires base and exponent.")
            result = math.pow(float(a), float(b))
        elif op == "sqrt":
            if float(a) < 0:
                raise ValueError("Cannot calculate square root of a negative number.")
            result = math.sqrt(float(a))
            b = None
        else:
            raise ValueError(f"Unknown operation: '{operation}'.")

        record = {
            "id": self._next_id,
            "operation": op,
            "a": float(a),
            "b": float(b) if b is not None else None,
            "result": result,
        }
        self.history.append(record)
        self._next_id += 1
        return result

    # --- READ (R) ---
    def get_history(self) -> List[Dict[str, Any]]:
        """Returns all calculation history records."""
        return self.history

    def get_record(self, record_id: int) -> Optional[Dict[str, Any]]:
        """Retrieves a single calculation record by its unique ID."""
        for record in self.history:
            if record["id"] == record_id:
                return record
        return None

    # --- UPDATE (U) ---
    def update_record(self, record_id: int, new_operation: str, new_a: float, new_b: Optional[float] = None) -> Dict[str, Any]:
        """
        Updates an existing calculation record by re-running the calculation with new inputs.
        """
        record = self.get_record(record_id)
        if not record:
            raise KeyError(f"Calculation record with ID {record_id} not found.")

        op = new_operation.strip().lower()
        result: float

        if op == "add":
            if new_b is None:
                raise ValueError("Operation 'add' requires two numbers.")
            result = float(new_a) + float(new_b)
        elif op == "subtract":
            if new_b is None:
                raise ValueError("Operation 'subtract' requires two numbers.")
            result = float(new_a) - float(new_b)
        elif op == "multiply":
            if new_b is None:
                raise ValueError("Operation 'multiply' requires two numbers.")
            result = float(new_a) * float(new_b)
        elif op == "divide":
            if new_b is None:
                raise ValueError("Operation 'divide' requires two numbers.")
            if float(new_b) == 0.0:
                raise ZeroDivisionError("Division by zero is not allowed.")
            result = float(new_a) / float(new_b)
        elif op == "power":
            if new_b is None:
                raise ValueError("Operation 'power' requires base and exponent.")
            result = math.pow(float(new_a), float(new_b))
        elif op == "sqrt":
            if float(new_a) < 0:
                raise ValueError("Cannot calculate square root of a negative number.")
            result = math.sqrt(float(new_a))
            new_b = None
        else:
            raise ValueError(f"Unknown operation: '{new_operation}'.")

        record["operation"] = op
        record["a"] = float(new_a)
        record["b"] = float(new_b) if new_b is not None else None
        record["result"] = result
        return record

    # --- DELETE (D) ---
    def delete_record(self, record_id: int) -> bool:
        """Deletes a calculation record by its ID. Returns True if deleted, False otherwise."""
        for i, record in enumerate(self.history):
            if record["id"] == record_id:
                self.history.pop(i)
                return True
        return False

    def clear_history(self) -> None:
        """Clears all calculation history."""
        self.history = []


# --- AUTOMATED TEST SUITE ---
class TestCRUDCalculator(unittest.TestCase):
    """Unit tests for CRUDCalculator operations and history management."""

    def setUp(self) -> None:
        self.calc = CRUDCalculator()

    def test_add_operation(self) -> None:
        res = self.calc.calculate("add", 10, 5)
        self.assertEqual(res, 15.0)
        self.assertEqual(len(self.calc.get_history()), 1)
        self.assertEqual(self.calc.get_history()[0]["result"], 15.0)

    def test_subtract_operation(self) -> None:
        res = self.calc.calculate("subtract", 20, 7)
        self.assertEqual(res, 13.0)

    def test_multiply_operation(self) -> None:
        res = self.calc.calculate("multiply", 6, 7)
        self.assertEqual(res, 42.0)

    def test_divide_operation(self) -> None:
        res = self.calc.calculate("divide", 100, 4)
        self.assertEqual(res, 25.0)

    def test_divide_by_zero(self) -> None:
        with self.assertRaises(ZeroDivisionError):
            self.calc.calculate("divide", 10, 0)

    def test_power_operation(self) -> None:
        res = self.calc.calculate("power", 2, 3)
        self.assertEqual(res, 8.0)

    def test_sqrt_operation(self) -> None:
        res = self.calc.calculate("sqrt", 25)
        self.assertEqual(res, 5.0)

    def test_sqrt_negative(self) -> None:
        with self.assertRaises(ValueError):
            self.calc.calculate("sqrt", -9)

    def test_read_and_get_record(self) -> None:
        self.calc.calculate("add", 2, 3)
        self.calc.calculate("multiply", 4, 5)
        record = self.calc.get_record(2)
        self.assertIsNotNone(record)
        if record:
            self.assertEqual(record["operation"], "multiply")
            self.assertEqual(record["result"], 20.0)

    def test_update_record(self) -> None:
        self.calc.calculate("add", 1, 1)
        updated = self.calc.update_record(1, "add", 10, 20)
        self.assertEqual(updated["result"], 30.0)
        self.assertEqual(updated["operation"], "add")

    def test_delete_record(self) -> None:
        self.calc.calculate("add", 1, 1)
        self.calc.calculate("multiply", 2, 2)
        self.assertEqual(len(self.calc.get_history()), 2)
        
        success = self.calc.delete_record(1)
        self.assertTrue(success)
        self.assertEqual(len(self.calc.get_history()), 1)
        self.assertEqual(self.calc.get_history()[0]["id"], 2)


# --- INTERACTIVE CLI ---
def run_cli() -> None:
    """Runs the interactive command-line interface for the CRUD calculator."""
    calc = CRUDCalculator()
    print("==================================================")
    print("      PYTHON CRUD CALCULATOR & HISTORY ENGINE     ")
    print("==================================================")
    print("Supported Operations: add, subtract, multiply, divide, power, sqrt")
    print("Commands: calc, list, get, update, delete, clear, test, exit")
    print("==================================================")

    while True:
        try:
            cmd = input("\ncalculator> ").strip().lower()
            if not cmd:
                continue

            if cmd in ("exit", "quit"):
                print("Exiting CRUD Calculator. Goodbye!")
                break

            elif cmd == "test":
                print("Running built-in automated test suite...")
                suite = unittest.defaultTestLoader.loadTestsFromTestCase(TestCRUDCalculator)
                runner = unittest.TextTestRunner(verbosity=2)
                result = runner.run(suite)
                if result.wasSuccessful():
                    print("\nAll tests passed successfully!")
                else:
                    print("\nSome tests failed.", file=sys.stderr)

            elif cmd == "calc":
                op = input("  Enter operation (add, subtract, multiply, divide, power, sqrt): ").strip()
                if op not in ("add", "subtract", "multiply", "divide", "power", "sqrt"):
                    print(f"Error: Invalid operation '{op}'.")
                    continue
                try:
                    a_val = float(input("  Enter first number (a): "))
                    b_val = None
                    if op != "sqrt":
                        b_val = float(input("  Enter second number (b): "))
                    
                    res = calc.calculate(op, a_val, b_val)
                    print(f"  --> Result: {res}")
                except ValueError as ve:
                    print(f"Error: {ve}")
                except ZeroDivisionError as zde:
                    print(f"Error: {zde}")

            elif cmd == "list":
                history = calc.get_history()
                if not history:
                    print("  History is empty.")
                else:
                    print("  --- Calculation History ---")
                    for rec in history:
                        b_str = f", b={rec['b']}" if rec['b'] is not None else ""
                        print(f"  ID: {rec['id']} | {rec['operation']}(a={rec['a']}{b_str}) = {rec['result']}")

            elif cmd == "get":
                try:
                    rid = int(input("  Enter record ID to view: "))
                    rec = calc.get_record(rid)
                    if rec:
                        print(f"  Found Record -> ID: {rec['id']}, Op: {rec['operation']}, a: {rec['a']}, b: {rec['b']}, Result: {rec['result']}")
                    else:
                        print(f"  Error: Record with ID {rid} not found.")
                except ValueError:
                    print("Error: Invalid ID entered.")

            elif cmd == "update":
                try:
                    rid = int(input("  Enter record ID to update: "))
                    rec = calc.get_record(rid)
                    if not rec:
                        print(f"  Error: Record with ID {rid} not found.")
                        continue
                    
                    op = input("  Enter new operation (add, subtract, multiply, divide, power, sqrt): ").strip()
                    a_val = float(input("  Enter new first number (a): "))
                    b_val = None
                    if op != "sqrt":
                        b_val = float(input("  Enter new second number (b): "))
                    
                    updated = calc.update_record(rid, op, a_val, b_val)
                    print(f"  --> Updated Successfully! New Result: {updated['result']}")
                except (ValueError, KeyError) as e:
                    print(f"Error: {e}")
                except ZeroDivisionError as zde:
                    print(f"Error: {zde}")

            elif cmd == "delete":
                try:
                    rid = int(input("  Enter record ID to delete: "))
                    success = calc.delete_record(rid)
                    if success:
                        print(f"  --> Record ID {rid} deleted successfully.")
                    else:
                        print(f"  Error: Record ID {rid} not found.")
                except ValueError:
                    print("Error: Invalid ID entered.")

            elif cmd == "clear":
                calc.clear_history()
                print("  --> Calculation history cleared.")

            else:
                print(f"Unknown command: '{cmd}'. Type 'calc', 'list', 'get', 'update', 'delete', 'clear', 'test', or 'exit'.")

        except (KeyboardInterrupt, EOFError):
            print("\nExiting CRUD Calculator. Goodbye!")
            break


if __name__ == "__main__":
    if len(sys.argv) > 1 and sys.argv[1] == "test":
        suite = unittest.defaultTestLoader.loadTestsFromTestCase(TestCRUDCalculator)
        runner = unittest.TextTestRunner(verbosity=2)
        result = runner.run(suite)
        sys.exit(0 if result.wasSuccessful() else 1)
    else:
        run_cli()
