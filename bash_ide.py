#!/usr/bin/env python3
"""
SwiftBash IDE - A specialized minimal editor for Bash scripting
with contextual help, syntax highlighting, and line-by-line evaluation
"""

import curses
import subprocess
import os
import re
import tempfile
from typing import List, Tuple, Dict, Optional
from dataclasses import dataclass, field

@dataclass
class BashKeywords:
    """Comprehensive Bash language definitions"""
    keywords = {
        'if', 'then', 'else', 'elif', 'fi', 'case', 'esac', 'for', 'select',
        'while', 'until', 'do', 'done', 'in', 'function', 'time', 'coproc',
        'declare', 'typeset', 'local', 'readonly', 'export', 'return',
        'break', 'continue', 'exit', 'source', 'eval', 'exec', 'trap',
        'shift', 'unset', 'let', 'read', 'echo', 'printf', 'test', 'true', 'false'
    }
    
    builtins = {
        'alias', 'bg', 'bind', 'builtin', 'caller', 'cd', 'command', 'compgen',
        'complete', 'compopt', 'dirs', 'disown', 'enable', 'fc', 'fg', 'getopts',
        'hash', 'help', 'history', 'jobs', 'kill', 'logout', 'mapfile', 'popd',
        'pushd', 'pwd', 'readarray', 'shopt', 'suspend', 'type', 'ulimit',
        'umask', 'unalias', 'wait', 'set'
    }
    
    common_commands = {
        'ls', 'grep', 'awk', 'sed', 'cat', 'cut', 'sort', 'uniq', 'head', 'tail',
        'find', 'xargs', 'wc', 'tr', 'tee', 'paste', 'join', 'diff', 'patch',
        'mkdir', 'rmdir', 'rm', 'cp', 'mv', 'touch', 'chmod', 'chown', 'ln',
        'tar', 'gzip', 'gunzip', 'zip', 'unzip', 'curl', 'wget', 'ssh', 'scp',
        'rsync', 'git', 'docker', 'npm', 'pip', 'make', 'gcc', 'python', 'node'
    }
    
    operators = {
        '&&', '||', '|', '>', '>>', '<', '<<', '&', ';', '$(', '${', '[[', ']]',
        '()', '{}', '=', '==', '!=', '-eq', '-ne', '-lt', '-le', '-gt', '-ge',
        '-z', '-n', '-e', '-f', '-d', '-r', '-w', '-x', '!', '&&', '||'
    }

@dataclass
class EvalResult:
    """Result of evaluating a line or block"""
    success: bool
    output: str
    error: str
    exit_code: int
    variables: Dict[str, str] = field(default_factory=dict)

class BashContext:
    """Maintains Bash execution context for line-by-line evaluation"""
    
    def __init__(self):
        self.variables: Dict[str, str] = {}
        self.functions: Dict[str, str] = {}
        self.history: List[str] = []
        self.temp_script = None
        
    def evaluate_line(self, line: str, accumulated_context: str = "") -> EvalResult:
        """Evaluate a single line with accumulated context"""
        if not line.strip() or line.strip().startswith('#'):
            return EvalResult(True, "", "", 0)
        
        # Create temporary script with context
        script = accumulated_context + "\n" + line + "\n"
        
        try:
            with tempfile.NamedTemporaryFile(mode='w', suffix='.sh', delete=False) as f:
                f.write(script)
                temp_file = f.name
            
            result = subprocess.run(
                ['bash', '-x', temp_file],
                capture_output=True,
                text=True,
                timeout=5
            )
            
            os.unlink(temp_file)
            
            # Extract variables from trace output
            variables = self._extract_variables(result.stderr)
            
            return EvalResult(
                success=result.returncode == 0,
                output=result.stdout,
                error=result.stderr,
                exit_code=result.returncode,
                variables=variables
            )
        except subprocess.TimeoutExpired:
            return EvalResult(False, "", "Execution timeout", -1)
        except Exception as e:
            return EvalResult(False, "", str(e), -1)
    
    def _extract_variables(self, trace: str) -> Dict[str, str]:
        """Extract variable assignments from bash -x trace"""
        variables = {}
        for line in trace.split('\n'):
            match = re.match(r'\+\+ (\w+)=(.*)', line)
            if match:
                variables[match.group(1)] = match.group(2)
        return variables

class BashEditor:
    """Main editor class with syntax highlighting and evaluation"""
    
    def __init__(self, stdscr):
        self.stdscr = stdscr
        self.lines: List[str] = [""]
        self.cursor_y = 0
        self.cursor_x = 0
        self.scroll_offset = 0
        self.mode = "EDIT"  # EDIT, EVAL, HELP
        self.context = BashContext()
        self.eval_results: Dict[int, EvalResult] = {}
        self.selected_line = 0
        self.keywords = BashKeywords()
        self.filename = None
        self.modified = False
        
        # Initialize colors
        curses.start_color()
        curses.use_default_colors()
        curses.init_pair(1, curses.COLOR_CYAN, -1)      # Keywords
        curses.init_pair(2, curses.COLOR_GREEN, -1)     # Strings
        curses.init_pair(3, curses.COLOR_YELLOW, -1)    # Comments
        curses.init_pair(4, curses.COLOR_RED, -1)       # Errors
        curses.init_pair(5, curses.COLOR_MAGENTA, -1)   # Functions
        curses.init_pair(6, curses.COLOR_BLUE, -1)      # Builtins
        curses.init_pair(7, curses.COLOR_WHITE, -1)     # Normal
        curses.init_pair(8, curses.COLOR_BLACK, curses.COLOR_CYAN)  # Status bar
        curses.init_pair(9, curses.COLOR_GREEN, -1)     # Success
        curses.init_pair(10, curses.COLOR_YELLOW, -1)   # Variables
        
        curses.curs_set(1)
        self.stdscr.keypad(True)
    
    def get_help_text(self, word: str) -> str:
        """Get contextual help for a word"""
        if word in self.keywords.keywords:
            return self._get_keyword_help(word)
        elif word in self.keywords.builtins:
            return self._get_builtin_help(word)
        else:
            return self._get_command_help(word)
    
    def _get_keyword_help(self, keyword: str) -> str:
        """Get help for Bash keywords"""
        help_text = {
            'if': 'if COMMANDS; then COMMANDS; fi - Conditional execution',
            'for': 'for NAME [in WORDS]; do COMMANDS; done - Loop over items',
            'while': 'while COMMANDS; do COMMANDS; done - Loop while condition true',
            'case': 'case WORD in [PATTERN [| PATTERN]...) COMMANDS ;;]... esac',
            'function': 'function NAME { COMMANDS; } - Define a function',
            'declare': 'declare [-aAfFgilnrtux] [-p] [name[=value] ...] - Declare variables',
            'local': 'local [option] name[=value] ... - Define local variables',
            'export': 'export [-fn] [name[=value] ...] - Set export attribute',
            'readonly': 'readonly [-aAf] [name[=value] ...] - Mark as readonly',
            'return': 'return [n] - Return from function with status n',
            'break': 'break [n] - Exit from loop',
            'continue': 'continue [n] - Continue to next iteration',
            'exit': 'exit [n] - Exit shell with status n',
        }
        return help_text.get(keyword, f'{keyword} - Bash keyword')
    
    def _get_builtin_help(self, builtin: str) -> str:
        """Get help for Bash builtins"""
        try:
            result = subprocess.run(
                ['bash', '-c', f'help {builtin}'],
                capture_output=True,
                text=True,
                timeout=1
            )
            if result.returncode == 0:
                return result.stdout[:200]
        except:
            pass
        return f'{builtin} - Bash builtin command'
    
    def _get_command_help(self, command: str) -> str:
        """Get help for external commands"""
        try:
            result = subprocess.run(
                ['man', '-f', command],
                capture_output=True,
                text=True,
                timeout=1
            )
            if result.returncode == 0:
                return result.stdout[:200]
            
            result = subprocess.run(
                [command, '--help'],
                capture_output=True,
                text=True,
                timeout=1
            )
            if result.returncode == 0:
                return result.stdout[:200]
        except:
            pass
        return f'{command} - External command'
    
    def highlight_line(self, line: str, y: int, is_current: bool = False):
        """Render line with syntax highlighting"""
        max_y, max_x = self.stdscr.getmaxyx()
        if y >= max_y - 3:
            return
        
        # Line number
        line_num = f"{y + self.scroll_offset + 1:4} "
        self.stdscr.addstr(y, 0, line_num, curses.color_pair(6))
        
        # Eval indicator
        eval_char = " "
        if y + self.scroll_offset in self.eval_results:
            result = self.eval_results[y + self.scroll_offset]
            eval_char = "✓" if result.success else "✗"
            color = curses.color_pair(9) if result.success else curses.color_pair(4)
            self.stdscr.addstr(y, 5, eval_char, color)
        
        x_offset = 7
        x = 0
        in_string = False
        string_char = None
        in_comment = False
        
        while x < len(line) and x_offset + x < max_x - 1:
            char = line[x]
            
            # Comments
            if char == '#' and not in_string:
                in_comment = True
                self.stdscr.addstr(y, x_offset + x, line[x:min(len(line), max_x - x_offset - 1)], 
                                 curses.color_pair(3))
                break
            
            # Strings
            if char in ('"', "'", '`') and (x == 0 or line[x-1] != '\\'):
                if not in_string:
                    in_string = True
                    string_char = char
                elif char == string_char:
                    in_string = False
                    string_char = None
                self.stdscr.addstr(y, x_offset + x, char, curses.color_pair(2))
                x += 1
                continue
            
            if in_string:
                self.stdscr.addstr(y, x_offset + x, char, curses.color_pair(2))
                x += 1
                continue
            
            # Keywords and words
            if char.isalpha() or char == '_':
                word_start = x
                while x < len(line) and (line[x].isalnum() or line[x] in ('_', '-')):
                    x += 1
                word = line[word_start:x]
                
                if word in self.keywords.keywords:
                    color = curses.color_pair(1)
                elif word in self.keywords.builtins:
                    color = curses.color_pair(6)
                elif word in self.keywords.common_commands:
                    color = curses.color_pair(5)
                else:
                    color = curses.color_pair(7)
                
                self.stdscr.addstr(y, x_offset + word_start, word, color)
                continue
            
            # Variables
            if char == '$':
                var_start = x
                x += 1
                if x < len(line) and line[x] == '{':
                    while x < len(line) and line[x] != '}':
                        x += 1
                    x += 1
                else:
                    while x < len(line) and (line[x].isalnum() or line[x] == '_'):
                        x += 1
                self.stdscr.addstr(y, x_offset + var_start, line[var_start:x], 
                                 curses.color_pair(10))
                continue
            
            # Default
            self.stdscr.addstr(y, x_offset + x, char, curses.color_pair(7))
            x += 1
    
    def draw_screen(self):
        """Draw the entire screen"""
        self.stdscr.clear()
        max_y, max_x = self.stdscr.getmaxyx()
        
        # Draw lines
        visible_lines = max_y - 3
        for i in range(visible_lines):
            line_idx = i + self.scroll_offset
            if line_idx < len(self.lines):
                is_current = (line_idx == self.cursor_y)
                self.highlight_line(self.lines[line_idx], i, is_current)
        
        # Status bar
        status_y = max_y - 3
        mode_text = f" {self.mode} "
        file_text = f" {self.filename or 'untitled'} "
        modified_text = " [+] " if self.modified else " "
        pos_text = f" {self.cursor_y + 1}:{self.cursor_x + 1} "
        
        try:
            self.stdscr.addstr(status_y, 0, " " * (max_x - 1), curses.color_pair(8))
            self.stdscr.addstr(status_y, 0, mode_text, curses.color_pair(8) | curses.A_BOLD)
            self.stdscr.addstr(status_y, len(mode_text), file_text[:max_x - len(mode_text) - 1], curses.color_pair(8))
            self.stdscr.addstr(status_y, max_x - len(pos_text) - len(modified_text),
                              modified_text, curses.color_pair(8))
            self.stdscr.addstr(status_y, max_x - len(pos_text), pos_text[:max_x - 1], curses.color_pair(8))
        except curses.error:
            pass
        
        # Help bar
        help_y = max_y - 2
        help_text = "^X=Exit ^S=Save ^E=Eval-Line ^B=Eval-Block ^A=Eval-All ^H=Help ^R=Run-Full"
        try:
            self.stdscr.addstr(help_y, 0, help_text[:max_x-1], curses.color_pair(7))
        except curses.error:
            pass
        
        # Output/help area
        output_y = max_y - 1
        if self.mode == "HELP":
            word = self.get_current_word()
            help_text = self.get_help_text(word).replace('\n', ' ')[:max_x-1]
            try:
                self.stdscr.addstr(output_y, 0, help_text, curses.color_pair(2))
            except curses.error:
                pass
        elif self.cursor_y in self.eval_results:
            result = self.eval_results[self.cursor_y]
            output = (result.output or result.error).replace('\n', ' ').replace('\r', '')[:max_x-1]
            color = curses.color_pair(9) if result.success else curses.color_pair(4)
            try:
                self.stdscr.addstr(output_y, 0, output, color)
            except curses.error:
                pass  # Ignore errors writing to last line
        
        # Position cursor
        screen_y = self.cursor_y - self.scroll_offset
        if 0 <= screen_y < visible_lines:
            self.stdscr.move(screen_y, 7 + min(self.cursor_x, max_x - 8))
        
        self.stdscr.refresh()
    
    def get_current_word(self) -> str:
        """Get word under cursor"""
        line = self.lines[self.cursor_y]
        if self.cursor_x >= len(line):
            return ""
        
        start = self.cursor_x
        while start > 0 and (line[start-1].isalnum() or line[start-1] in ('_', '-')):
            start -= 1
        
        end = self.cursor_x
        while end < len(line) and (line[end].isalnum() or line[end] in ('_', '-')):
            end += 1
        
        return line[start:end]
    
    def evaluate_line(self, line_num: int):
        """Evaluate a single line"""
        if line_num >= len(self.lines):
            return
        
        # Build context from previous lines
        context = "\n".join(self.lines[:line_num])
        line = self.lines[line_num]
        
        result = self.context.evaluate_line(line, context)
        self.eval_results[line_num] = result
        self.mode = "EVAL"
    
    def evaluate_block(self):
        """Evaluate from start to current line"""
        for i in range(self.cursor_y + 1):
            self.evaluate_line(i)
        self.mode = "EVAL"
    
    def evaluate_all(self):
        """Evaluate all lines"""
        for i in range(len(self.lines)):
            self.evaluate_line(i)
        self.mode = "EVAL"
    
    def run_full_script(self):
        """Run entire script as one"""
        script = "\n".join(self.lines)
        try:
            with tempfile.NamedTemporaryFile(mode='w', suffix='.sh', delete=False) as f:
                f.write(script)
                temp_file = f.name
            
            # Run in a way that shows output
            subprocess.run(['bash', temp_file])
            os.unlink(temp_file)
        except Exception as e:
            self.stdscr.addstr(self.stdscr.getmaxyx()[0] - 1, 0, 
                             f"Error: {str(e)}", curses.color_pair(4))
    
    def save_file(self):
        """Save file"""
        if not self.filename:
            self.filename = self.prompt("Save as: ")
            if not self.filename:
                return
        
        try:
            with open(self.filename, 'w') as f:
                f.write("\n".join(self.lines))
            self.modified = False
            self.show_message(f"Saved to {self.filename}")
        except Exception as e:
            self.show_message(f"Error: {str(e)}", error=True)
    
    def load_file(self, filename: str):
        """Load file"""
        try:
            with open(filename, 'r') as f:
                self.lines = f.read().split('\n')
            self.filename = filename
            self.modified = False
            self.cursor_y = 0
            self.cursor_x = 0
        except Exception as e:
            self.show_message(f"Error: {str(e)}", error=True)
    
    def prompt(self, message: str) -> str:
        """Show input prompt"""
        max_y, max_x = self.stdscr.getmaxyx()
        self.stdscr.addstr(max_y - 1, 0, " " * max_x)
        self.stdscr.addstr(max_y - 1, 0, message)
        curses.echo()
        curses.curs_set(1)
        result = self.stdscr.getstr(max_y - 1, len(message)).decode('utf-8')
        curses.noecho()
        return result
    
    def show_message(self, message: str, error: bool = False):
        """Show message in status area"""
        max_y, max_x = self.stdscr.getmaxyx()
        color = curses.color_pair(4) if error else curses.color_pair(9)
        self.stdscr.addstr(max_y - 1, 0, " " * max_x)
        self.stdscr.addstr(max_y - 1, 0, message[:max_x-1], color)
        self.stdscr.refresh()
        curses.napms(1500)
    
    def handle_key(self, key):
        """Handle keyboard input"""
        max_y, max_x = self.stdscr.getmaxyx()
        visible_lines = max_y - 3
        
        # Control keys
        if key == 24:  # Ctrl+X
            return False
        elif key == 19:  # Ctrl+S
            self.save_file()
            return True
        elif key == 5:  # Ctrl+E
            self.evaluate_line(self.cursor_y)
            return True
        elif key == 2:  # Ctrl+B
            self.evaluate_block()
            return True
        elif key == 1:  # Ctrl+A (for Eval All, overriding home)
            self.evaluate_all()
            return True
        elif key == 8 or key == 18:  # Ctrl+H or Ctrl+R
            if key == 18:  # Ctrl+R
                self.run_full_script()
            else:  # Ctrl+H
                self.mode = "HELP" if self.mode != "HELP" else "EDIT"
            return True
        
        # Navigation
        elif key == curses.KEY_UP:
            if self.cursor_y > 0:
                self.cursor_y -= 1
                self.cursor_x = min(self.cursor_x, len(self.lines[self.cursor_y]))
                if self.cursor_y < self.scroll_offset:
                    self.scroll_offset = self.cursor_y
            self.mode = "EDIT"
        elif key == curses.KEY_DOWN:
            if self.cursor_y < len(self.lines) - 1:
                self.cursor_y += 1
                self.cursor_x = min(self.cursor_x, len(self.lines[self.cursor_y]))
                if self.cursor_y >= self.scroll_offset + visible_lines:
                    self.scroll_offset = self.cursor_y - visible_lines + 1
            self.mode = "EDIT"
        elif key == curses.KEY_LEFT:
            if self.cursor_x > 0:
                self.cursor_x -= 1
            elif self.cursor_y > 0:
                self.cursor_y -= 1
                self.cursor_x = len(self.lines[self.cursor_y])
            self.mode = "EDIT"
        elif key == curses.KEY_RIGHT:
            if self.cursor_x < len(self.lines[self.cursor_y]):
                self.cursor_x += 1
            elif self.cursor_y < len(self.lines) - 1:
                self.cursor_y += 1
                self.cursor_x = 0
            self.mode = "EDIT"
        
        # Editing
        elif key == 10 or key == curses.KEY_ENTER:  # Enter
            line = self.lines[self.cursor_y]
            self.lines[self.cursor_y] = line[:self.cursor_x]
            self.lines.insert(self.cursor_y + 1, line[self.cursor_x:])
            self.cursor_y += 1
            self.cursor_x = 0
            self.modified = True
            self.mode = "EDIT"
        elif key == curses.KEY_BACKSPACE or key == 127:
            if self.cursor_x > 0:
                line = self.lines[self.cursor_y]
                self.lines[self.cursor_y] = line[:self.cursor_x-1] + line[self.cursor_x:]
                self.cursor_x -= 1
                self.modified = True
            elif self.cursor_y > 0:
                line = self.lines.pop(self.cursor_y)
                self.cursor_y -= 1
                self.cursor_x = len(self.lines[self.cursor_y])
                self.lines[self.cursor_y] += line
                self.modified = True
            self.mode = "EDIT"
        elif key == curses.KEY_DC:  # Delete
            line = self.lines[self.cursor_y]
            if self.cursor_x < len(line):
                self.lines[self.cursor_y] = line[:self.cursor_x] + line[self.cursor_x+1:]
                self.modified = True
            self.mode = "EDIT"
        elif 32 <= key <= 126:  # Printable characters
            char = chr(key)
            line = self.lines[self.cursor_y]
            self.lines[self.cursor_y] = line[:self.cursor_x] + char + line[self.cursor_x:]
            self.cursor_x += 1
            self.modified = True
            self.mode = "EDIT"
        
        return True
    
    def run(self):
        """Main editor loop"""
        self.draw_screen()
        
        while True:
            try:
                key = self.stdscr.getch()
                if not self.handle_key(key):
                    break
                self.draw_screen()
            except KeyboardInterrupt:
                break
        
        return True

def main(stdscr):
    """Main entry point"""
    editor = BashEditor(stdscr)
    
    # Check if file argument provided
    import sys
    if len(sys.argv) > 1:
        editor.load_file(sys.argv[1])
    
    editor.run()

if __name__ == "__main__":
    import sys

    # Check if running in an interactive terminal
    if not sys.stdin.isatty() or not sys.stdout.isatty():
        print("Error: SwiftBash IDE requires an interactive terminal.", file=sys.stderr)
        print("", file=sys.stderr)
        print("Alternative options:", file=sys.stderr)
        print("  swiftbash_cli -e <file>    Execute script with trace output", file=sys.stderr)
        print("  swiftbash_cli -l <file>    Lint/check script with shellcheck", file=sys.stderr)
        print("  swiftbash_cli -c 'cmd'     Execute a command directly", file=sys.stderr)
        print("", file=sys.stderr)
        print("To use the full IDE, run from an interactive terminal.", file=sys.stderr)
        sys.exit(1)

    curses.wrapper(main)
