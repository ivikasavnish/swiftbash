#!/bin/bash
# Example 4: Function Development and Testing
# Try: Define functions and test with Ctrl+B

# Simple function
function greet() {
  echo "Hello, $1!"
}

# Function with return value
function add() {
  local a=$1
  local b=$2
  echo $((a + b))
}

# Function with local variables
function calculate_area() {
  local width=$1
  local height=$2
  local area=$((width * height))
  echo "Area: $area"
}

# Function with validation
function validate_age() {
  local age=$1
  if [ $age -lt 0 ]; then
    echo "Error: Age cannot be negative"
    return 1
  elif [ $age -gt 150 ]; then
    echo "Error: Age seems invalid"
    return 1
  else
    echo "Valid age: $age"
    return 0
  fi
}

# Function that modifies global variable
counter=0
function increment_counter() {
  counter=$((counter + 1))
  echo "Counter: $counter"
}

# Test the functions (use Ctrl+B to evaluate with context)
greet "World"
greet "Alice"

result=$(add 10 20)
echo "10 + 20 = $result"

calculate_area 5 10

validate_age 25
validate_age -5

increment_counter
increment_counter
increment_counter
echo "Final counter: $counter"

# Recursive function
function factorial() {
  local n=$1
  if [ $n -le 1 ]; then
    echo 1
  else
    local prev=$(factorial $((n - 1)))
    echo $((n * prev))
  fi
}

echo "Factorial of 5: $(factorial 5)"
