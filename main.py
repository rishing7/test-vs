# Import sum from .private_def.private

# Fix import for script execution
import sys
import os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".private_def"))
from private import sum

# Example usage
if __name__ == "__main__":
	result = sum(2, 3)
	print(f"Sum: {result}")
