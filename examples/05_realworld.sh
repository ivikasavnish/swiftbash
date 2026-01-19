#!/bin/bash
# Example 5: Real-world Script - Log Analyzer
# Try: Evaluate sections with Ctrl+B to test incrementally

# Configuration
LOG_FILE="/var/log/system.log"
ERROR_PATTERN="error|fail|critical"
REPORT_FILE="log_report.txt"

# Function to check if log file exists
function check_log_file() {
  if [ ! -f "$LOG_FILE" ]; then
    echo "Warning: Log file not found: $LOG_FILE"
    echo "Using demo mode..."
    return 1
  fi
  return 0
}

# Function to count total lines
function count_lines() {
  if [ -f "$LOG_FILE" ]; then
    wc -l < "$LOG_FILE"
  else
    echo "0"
  fi
}

# Function to find errors
function find_errors() {
  if [ -f "$LOG_FILE" ]; then
    grep -iE "$ERROR_PATTERN" "$LOG_FILE" | wc -l
  else
    echo "0"
  fi
}

# Function to get recent entries
function get_recent() {
  local count=${1:-10}
  if [ -f "$LOG_FILE" ]; then
    tail -n "$count" "$LOG_FILE"
  else
    echo "No recent entries"
  fi
}

# Function to generate report
function generate_report() {
  local total=$(count_lines)
  local errors=$(find_errors)
  
  echo "=== Log Analysis Report ===" > "$REPORT_FILE"
  echo "Generated: $(date)" >> "$REPORT_FILE"
  echo "Log file: $LOG_FILE" >> "$REPORT_FILE"
  echo "Total lines: $total" >> "$REPORT_FILE"
  echo "Error count: $errors" >> "$REPORT_FILE"
  echo "" >> "$REPORT_FILE"
  echo "Recent entries:" >> "$REPORT_FILE"
  get_recent 5 >> "$REPORT_FILE"
  
  echo "Report saved to: $REPORT_FILE"
}

# Main execution
echo "Starting log analysis..."
check_log_file
status=$?

if [ $status -eq 0 ]; then
  echo "Analyzing log file..."
  generate_report
else
  echo "Demo mode: Analysis skipped"
fi

echo "Analysis complete!"
