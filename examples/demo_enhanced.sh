#!/bin/bash
# Demo Script for SwiftBash Enhanced IDE
# This demonstrates all three panes working together

# STEP 1: Variable Tracking (Watch right pane!)
# Press Ctrl+E on each line to see variables appear in right pane
name="Alice"
age=30
city="San Francisco"
email="alice@example.com"

# STEP 2: Command with inline values (See → values!)
# Press Ctrl+E to see the result inline
echo "User: $name"
echo "Age: $age"
echo "Location: $city"

# STEP 3: Arithmetic (Watch the calculation result!)
year=2026
birth_year=$((year - age))
echo "Born in: $birth_year"

# STEP 4: Using grep - Try the cheatsheet!
# Place cursor on 'grep' and press Ctrl+C
# Bottom pane will show grep examples!
echo "apple banana orange" | grep "banana"

# STEP 5: Using awk - Another cheatsheet!
# Place cursor on 'awk' and press Ctrl+C
# See awk usage examples!
echo "John 25 NYC" | awk '{print $1, $3}'

# STEP 6: Using cut
# Cursor on 'cut', press Ctrl+C for examples
echo "name:age:city" | cut -d: -f1,3

# STEP 7: Array operations (Watch variables pane!)
fruits=("apple" "banana" "orange" "grape")
echo "First fruit: ${fruits[0]}"
echo "All fruits: ${fruits[@]}"
echo "Count: ${#fruits[@]}"

# STEP 8: Conditional logic (Press Ctrl+B to evaluate block)
if [ $age -ge 18 ]; then
  status="adult"
else
  status="minor"
fi
echo "Status: $status"

# STEP 9: Loop (Evaluate block to see iterations)
total=0
for i in {1..5}; do
  total=$((total + i))
  echo "Running total: $total"
done

# STEP 10: Function definition and use
function greet_user() {
  local user=$1
  local msg="Hello, $user! Welcome to SwiftBash!"
  echo "$msg"
}

# Call the function
result=$(greet_user "$name")
echo "$result"

# FINAL: Check the right pane - you should see all these variables:
# - name, age, city, email
# - year, birth_year
# - fruits (array)
# - status, total
# - result

echo "====================================="
echo "Demo Complete!"
echo "====================================="
echo ""
echo "What you learned:"
echo "1. Right pane tracks ALL variables"
echo "2. Inline → values show results"
echo "3. Bottom pane shows output"
echo "4. Ctrl+C on commands shows cheatsheets"
echo "5. Ctrl+E evaluates single line"
echo "6. Ctrl+B evaluates from start to cursor"
echo ""
echo "Try placing cursor on grep, awk, cut"
echo "and press Ctrl+C to see examples!"
