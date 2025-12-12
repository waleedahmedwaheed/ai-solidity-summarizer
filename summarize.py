import sys
from pathlib import Path


# Placeholder AI summary function
# In real use, integrate OpenAI API or another NLP model


def summarize_contract(file_path: str) -> str:
try:
with open(file_path, 'r') as f:
code = f.read()
except FileNotFoundError:
return f"File not found: {file_path}"


# Very basic pseudo-summary
lines = code.splitlines()
contract_name = None
functions = []
for line in lines:
line = line.strip()
if line.startswith('contract '):
contract_name = line.split()[1].split('{')[0]
elif line.startswith('function '):
func_name = line.split()[1].split('(')[0]
functions.append(func_name)


summary = f"Contract Name: {contract_name}\nFunctions: {', '.join(functions)}"
return summary


if __name__ == '__main__':
if len(sys.argv) != 2:
print("Usage: python summarize.py <path_to_solidity_file>")
sys.exit(1)


file_path = sys.argv[1]
print(summarize_contract(file_path))