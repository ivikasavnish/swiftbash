#!/bin/bash
# Example 1: Variable Testing and Manipulation
# Try: Open in SwiftBash and press Ctrl+E on each line

# Basic variable assignment
name="Alice"
age=30
city="New York"

# String manipulation
greeting="Hello, $name!"
full_info="$name is $age years old and lives in $city"

# Arithmetic operations
year=2026
birth_year=$((year - age))
next_age=$((age + 1))

# Command substitution
current_date=$(date +%Y-%m-%d)
user=$(whoami)
current_dir=$(pwd)

# Array operations
fruits=("apple" "banana" "orange")
first_fruit=${fruits[0]}
fruit_count=${#fruits[@]}

# Test each line with Ctrl+E to see immediate results!
echo "Name: $name"
echo "Birth year: $birth_year"
echo "Current user: $user"
echo "First fruit: $first_fruit"
