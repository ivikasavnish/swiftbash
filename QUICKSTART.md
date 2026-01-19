# SwiftBash IDE - Quick Start (5 Minutes)

## Installation (30 seconds)

```bash
cd ~/swiftbash
chmod +x swiftbash bash_ide.py
./test_installation.sh
```

## Your First Session (2 minutes)

### Step 1: Launch
```bash
./swiftbash
```

You'll see three panes:
- **Left**: Editor (write code here)
- **Right**: Variables (see values here)
- **Bottom**: Output/Help (see results here)

### Step 2: Write & Test
Type this in the editor:
```bash
name="Alice"
```

Press **Ctrl+E** (Evaluate Line)

Watch what happens:
- ✓ appears next to line number
- Right pane shows: `name=Alice`
- `→Alice` appears inline

### Step 3: Use the Variable
Type:
```bash
echo "Hello, $name"
```

Press **Ctrl+E**

Watch:
- ✓ appears
- Bottom pane shows: `Hello, Alice`
- `→Hello, Alice` appears inline

### Step 4: Get Help
Type:
```bash
grep "pattern" file
```

Place cursor on the word `grep`, press **Ctrl+C**

Watch:
- Bottom pane switches to cheatsheet
- Shows 10 grep examples!
- Press Ctrl+C again to close

### Step 5: Save
Press **Ctrl+S**
- Enter filename: `test.sh`
- File saved!

Press **Ctrl+X** to exit.

## Try an Example (2 minutes)

```bash
./swiftbash examples/demo_enhanced.sh
```

Follow the script:
1. Press Ctrl+E on each line
2. Watch variables appear in right pane
3. See inline values: `→result`
4. Place cursor on `grep`, press Ctrl+C
5. Place cursor on `awk`, press Ctrl+C
6. Press Ctrl+B to evaluate entire block

## Quick Reference

| Key | What It Does |
|-----|--------------|
| **Ctrl+E** | Test current line |
| **Ctrl+B** | Test from start to here |
| **Ctrl+C** | Show cheatsheet for command |
| **Ctrl+S** | Save file |
| **Ctrl+X** | Exit |

## Visual Guide

```
Left Pane:              Right Pane:         Bottom Pane:
1  ✓ →Alice            ┌─Variables─┐       ┌─Output────┐
   name="Alice"        │name=Alice │       │Hello,Alice│
2  ✓ →Hello,Alice      │age=30     │       │Age: 30    │
   echo "Hello,$name"  │           │       └───────────┘
                       └───────────┘       Or cheatsheet
                                          when Ctrl+C
```

## Commands with Cheatsheets

Press Ctrl+C when cursor is on:
- **grep** - Search text
- **awk** - Process columns
- **sed** - Transform text  
- **cut** - Extract fields
- **sort** - Sort lines
- **find** - Find files
- **curl** - HTTP requests
- **git** - Version control
- **tar** - Archives
- **tr**, **wc**, **xargs**

## Common Workflows

### Writing New Script
```bash
./swiftbash
# Type line
# Press Ctrl+E (test it!)
# Type next line
# Press Ctrl+E (test it!)
# Continue...
# Press Ctrl+S (save)
```

### Debugging Existing
```bash
./swiftbash myscript.sh
# Move to problem line
# Press Ctrl+B (eval up to here)
# Check right pane (variables OK?)
# Check bottom pane (what's the error?)
# Fix it
# Press Ctrl+B again
```

### Learning Command
```bash
./swiftbash
# Type command with cursor on it
# Press Ctrl+C
# Read examples
# Try one with Ctrl+E
# Experiment!
```

## What You Learned

✓ Three-pane layout (editor, variables, output)
✓ Ctrl+E evaluates current line
✓ Ctrl+B evaluates block
✓ Ctrl+C shows cheatsheets
✓ Variables auto-track in right pane
✓ Inline values show results
✓ Visual indicators (✓/✗)

## Next Steps

1. Read **REFERENCE.md** - Quick reference card
2. Read **LAYOUT.md** - Detailed pane guide
3. Try all **examples/*.sh** - Practice scripts
4. Read **README.md** - Full documentation

## Tips

💡 **Start small** - Test one line at a time
💡 **Use Ctrl+C** - Learn commands interactively  
💡 **Watch variables** - Right pane shows everything
💡 **Check inline** - `→value` shows results immediately
💡 **Build incrementally** - Test as you go

---

**Ready to start?** Run: `./swiftbash examples/demo_enhanced.sh`

Happy scripting! 🚀
