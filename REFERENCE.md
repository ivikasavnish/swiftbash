# SwiftBash IDE - Quick Reference Card

## Screen Layout

```
┌─────────────────────────────────────┬──────────────────┐
│  EDITOR PANE                        │  VARIABLES PANE  │
│  - Line numbers                     │                  │
│  - Eval indicators (✓/✗)            │  name=value      │
│  - Inline values (→ result)         │  age=30          │
│  - Syntax highlighting              │  city=NY         │
│  - Your bash code here              │                  │
├─────────────────────────────────────┴──────────────────┤
│  BOTTOM PANE (Output / Cheatsheet)                     │
│  - Shows command output when evaluated                 │
│  - Shows cheatsheet when Ctrl+C pressed on command     │
└────────────────────────────────────────────────────────┘
```

## Keyboard Shortcuts

| Key | Action | Description |
|-----|--------|-------------|
| **Ctrl+E** | Evaluate Line | Run current line with previous context |
| **Ctrl+B** | Evaluate Block | Run from start to current line |
| **Ctrl+C** | Cheatsheet | Show/hide cheatsheet for command under cursor |
| **Ctrl+S** | Save | Save current file |
| **Ctrl+X** | Exit | Exit editor |
| **Arrow Keys** | Navigate | Move cursor around |
| **Enter** | New Line | Insert new line |
| **Backspace** | Delete | Delete character |

## Visual Indicators

- `✓` - Line executed successfully
- `✗` - Line failed (check output pane)
- `→ value` - Inline display of line result
- **Cyan** - Bash keywords (if, for, while)
- **Blue** - Bash builtins (cd, echo, read)
- **Magenta** - Common commands (grep, awk, sed)
- **Green** - Strings
- **Yellow** - Comments and variables
- **Red** - Errors

## Commands with Cheatsheets

Place cursor on any of these commands and press **Ctrl+C**:

- **grep** - Text search and filtering
- **awk** - Text processing and column extraction
- **sed** - Stream editing and text transformation
- **cut** - Extract columns from text
- **sort** - Sort lines of text
- **find** - Find files and directories
- **tar** - Archive creation and extraction
- **curl** - HTTP requests and downloads
- **git** - Version control operations
- **xargs** - Build command lines from input
- **tr** - Character translation
- **wc** - Word, line, byte counts

## Usage Patterns

### 1. Quick Variable Testing
```bash
name="Alice"          # Ctrl+E → see ✓
echo "Hello, $name"   # Ctrl+E → see "Hello, Alice" in output
```

### 2. Debug with Context
```bash
x=10                  # Ctrl+E
y=20                  # Ctrl+E (x still available)
sum=$((x + y))       # Ctrl+E (both x,y available)
```

### 3. Function Development
```bash
function greet() {    # Define
  echo "Hi, $1"
}
greet "World"        # Ctrl+B to test with context
```

### 4. Learn Command Syntax
```bash
grep "pattern" file   # Place cursor on 'grep', press Ctrl+C
                      # Cheatsheet appears in bottom pane!
```

### 5. Track Variables
All variables from evaluated lines appear in right pane:
- Automatically updated as you evaluate
- Shows values from context up to cursor
- Scrollable if many variables

## Tips

1. **Work incrementally**: Evaluate each line with Ctrl+E as you write
2. **Use Ctrl+B**: For testing complete blocks (functions, loops)
3. **Check right pane**: See all variable values at a glance
4. **Learn commands**: Press Ctrl+C on grep/awk/sed to see examples
5. **Watch inline values**: The `→ value` shows what each line produces

## Common Workflows

### Workflow 1: Writing a New Script
1. Write first line
2. Press Ctrl+E to test
3. See ✓ indicator and value
4. Write next line using previous variables
5. Press Ctrl+E again
6. Repeat until done
7. Press Ctrl+S to save

### Workflow 2: Debugging Existing Script
1. Open file: `./swiftbash script.sh`
2. Move to suspicious line
3. Press Ctrl+B to evaluate up to that line
4. Check variables in right pane
5. Check output in bottom pane
6. Fix the issue
7. Re-evaluate with Ctrl+B

### Workflow 3: Learning New Commands
1. Type a command (e.g., `grep`)
2. Place cursor on command name
3. Press Ctrl+C
4. Read examples in bottom pane
5. Try examples with Ctrl+E
6. See results immediately

## Example Session

```bash
# Start editor
./swiftbash

# Type and test:
fruits=("apple" "banana" "orange")    # Ctrl+E
echo ${fruits[0]}                      # Ctrl+E → see "apple"
echo ${#fruits[@]}                     # Ctrl+E → see "3"

# Right pane shows:
# fruits=(apple banana orange)

# Need help with awk?
ls | awk '{print $1}'                  # Cursor on 'awk', Ctrl+C
# Bottom pane shows awk cheatsheet!
```

## Troubleshooting

**Q: Cheatsheet not showing**
- Cursor must be exactly on command name
- Only works for supported commands (see list above)
- Press Ctrl+C again to toggle off

**Q: Variables not showing**
- Only evaluated lines show variables
- Must press Ctrl+E or Ctrl+B first
- Right pane shows vars up to cursor position

**Q: Evaluation fails**
- Check ✗ indicator
- Read error in bottom pane
- Fix syntax and re-evaluate

**Q: Screen too small**
- Minimum recommended: 80x24
- Panes adjust automatically
- Try larger terminal window

## Advanced Features

### Variable Tracking
- Automatically extracts variables from bash `set` output
- Shows values truncated to 50 characters
- Updates as you evaluate more lines
- Filters out bash internals

### Context Preservation
- Each evaluation includes all previous lines
- Functions defined earlier remain available
- Variables from earlier lines accessible
- Simulates incremental script execution

### Smart Command Detection
- Recognizes 40+ common commands
- Highlights based on type (keyword, builtin, command)
- Context-aware help system
- Integrated cheatsheets for learning

## Files

- `swiftbash` - Main CLI wrapper
- `bash_ide.py` - Enhanced multi-pane IDE
- `examples/` - Example scripts to try
- `README.md` - Full documentation
- `QUICKSTART.md` - 5-minute tutorial

## Getting Help

- In-IDE: Press Ctrl+C on commands for cheatsheet
- Documentation: Read README.md
- Examples: Try scripts in examples/ directory
- Tutorial: Follow QUICKSTART.md

---

**Remember**: The three panes work together:
- **Left**: Write and edit code
- **Right**: Monitor variable values  
- **Bottom**: See output or get help

Happy Bash scripting! 🚀
