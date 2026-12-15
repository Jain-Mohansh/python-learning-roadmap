"""Compare the running interpreter with its base installation."""
import sys

print("Interpreter:", sys.executable)
print("Environment:", sys.prefix)
print("Base installation:", sys.base_prefix)
