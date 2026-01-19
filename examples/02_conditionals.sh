#!/bin/bash
# Example 2: Conditional Logic Testing
# Try: Use Ctrl+B to evaluate blocks

# Simple if statement
x=10
if [ $x -gt 5 ]; then
  echo "x is greater than 5"
fi

# If-else
score=85
if [ $score -ge 90 ]; then
  echo "Grade: A"
elif [ $score -ge 80 ]; then
  echo "Grade: B"
elif [ $score -ge 70 ]; then
  echo "Grade: C"
else
  echo "Grade: F"
fi

# String comparisons
status="active"
if [ "$status" = "active" ]; then
  echo "System is active"
fi

# File tests
test_file="/etc/hosts"
if [ -f "$test_file" ]; then
  echo "$test_file exists"
fi

# Logical operators
age=25
if [ $age -ge 18 ] && [ $age -le 65 ]; then
  echo "Working age"
fi

# Case statement
fruit="apple"
case $fruit in
  apple)
    echo "It's an apple"
    ;;
  banana)
    echo "It's a banana"
    ;;
  *)
    echo "Unknown fruit"
    ;;
esac
