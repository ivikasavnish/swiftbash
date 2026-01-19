#!/bin/bash
# Example 3: Loop Testing
# Try: Use Ctrl+B to see each iteration

# For loop with list
echo "=== Basic for loop ==="
for i in 1 2 3 4 5; do
  echo "Number: $i"
done

# For loop with range
echo "=== Range loop ==="
for i in {1..5}; do
  echo "Count: $i"
done

# For loop with C-style syntax
echo "=== C-style loop ==="
for ((i=1; i<=3; i++)); do
  echo "Iteration $i"
done

# While loop
echo "=== While loop ==="
counter=1
while [ $counter -le 3 ]; do
  echo "Counter: $counter"
  counter=$((counter + 1))
done

# Until loop
echo "=== Until loop ==="
num=1
until [ $num -gt 3 ]; do
  echo "Num: $num"
  num=$((num + 1))
done

# Loop with break
echo "=== Loop with break ==="
for i in {1..10}; do
  if [ $i -eq 5 ]; then
    echo "Breaking at $i"
    break
  fi
  echo "Value: $i"
done

# Loop with continue
echo "=== Loop with continue ==="
for i in {1..5}; do
  if [ $i -eq 3 ]; then
    echo "Skipping $i"
    continue
  fi
  echo "Processing: $i"
done
