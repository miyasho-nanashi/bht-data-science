# CS for Big Data — Week 3 Lecture Notes
**BHT Berlin | WS 2026/27 | Oct 19, 2026**

---

## Topics Covered
- A2: Understanding the Terminal (A2.1–A2.5)
- A3: Java & Python Setup
- A4: Git Setup
- Storage devices (lecture theory)

---

## A2.1 — Terminal & Shell

### What is a Terminal?
A **terminal** is a program that emulates a hardware text interface — screen for output, keyboard for input. Originally a physical device (e.g. VT100 by DEC, 1978). Today it is software (Terminal.app, iTerm2).

### What is a Shell?
A **shell** is a process running inside the terminal that reads commands from `stdin`, interprets them, and executes them — or forks a child process to run them.

Popular shells: `bash` (most Unix/Linux), `zsh` (Mac default), `sh` (original Bourne shell).

### What is a Unix Process?
A **process** is a running program with:
- A unique process ID (PID)
- Its own memory (stack, heap, static data)
- Environment variables
- I/O connectors: `stdin`, `stdout`, `stderr`

A **program** is a static file on disk. A **process** is that program actively running in memory.

### How does `|` (pipe) work?
The shell creates a **pipe** — a kernel data structure — connecting `stdout` of one process to `stdin` of the next. Data flows left to right.

```bash
cat hello.txt | sed 's/./&\n/g' | wc
```

**Process counts (including the terminal process):**
- `javac HelloWorld.java` → **3 processes**: terminal + shell + javac
- `ls -la | grep '...'` → **4 processes**: terminal + shell + ls + grep

### ASCII vs UTF-8

| | ASCII | UTF-8 |
|---|---|---|
| Year | 1963 | 1992 (Ken Thompson + Rob Pike) |
| Characters | 128 | 1.1 million+ |
| Bytes per char | 1 | 1–4 (variable) |
| Compatible | — | ASCII is valid UTF-8 |

Test UTF-8:
```bash
echo I\'d pay 10€ to see 10€ here
```

### ANSI Escape Sequences
Special codes starting with ESC (`\033`) to control terminal color and cursor position.

```bash
echo -e "Hello \033[31;1mWorld\033[0m - Hello \033[34;1mUniverse\033[0m !"
```

### Pretty Prompt (PS1)
```bash
echo $PS1
export PS1="\[\033[32m\]\u@\h \[\033[34m\]\w\[\033[0m\]\$ "
```

### Who is Ken Thompson?
- Co-created **Unix** with Dennis Ritchie at Bell Labs (1969)
- Co-created the **B language** (predecessor to C)
- Co-created **UTF-8** with Rob Pike (1992)
- Co-created **Go** at Google (2009)
- **Turing Award** 1983 (with Dennis Ritchie)

---

## A2.2 — Filesystem & HOME

### What is a Filesystem?
Software + data structures tracking which files live in which disk blocks. Each file has an **inode** storing metadata: size, permissions, timestamps, and block pointers.

### Filesystem Structure
```
/               ← root directory
├── bin/        ← system binaries
├── etc/        ← system config
├── usr/bin/    ← user binaries (grep, python3...)
└── Users/shmiyazaki/   ← $HOME (on Mac)
```

### Paths
- **Absolute**: starts at `/` — works from anywhere
- **Relative**: starts from current directory — uses `.` (current) and `..` (parent)

### Key Commands
```bash
cd              # go to $HOME
pwd             # print working directory
ls -la          # list all files including dotfiles
realpath .      # show absolute path resolving symlinks
mount           # show mounted filesystems (Mac)
df -h           # show disk usage
ln -s /usr/lib usl   # create symbolic link
```

### $HOME
- Defined in environment variable `$HOME`
- Shell starts here when a new terminal opens
- Where all user dotfiles and config live

---

## A2.3 — Processes & Environment Variables

### Process Creation: fork() and exec()
1. Parent calls `fork()` → OS duplicates the process
2. `fork()` returns child PID (>0) to parent, returns 0 to child
3. Child calls `exec(program)` → replaces itself with new program
4. Parent calls `wait()` → waits for child to finish

### Local vs Global Variables
```bash
MY_VAR="hello"           # local — current shell only
export MY_VAR="hello"    # global — inherited by child processes
unset MY_VAR             # remove variable
env                      # list all environment variables
```

### $PATH
Colon-separated list of directories shell searches for commands:
```bash
echo $PATH
echo $PATH | tr ':' '\n'    # pretty print one per line
which python3               # show which PATH dir python3 was found in
```

If a command is not in PATH → `command not found`.
Set PATH in `~/.bash_profile` so it persists across sessions.

---

## A2.4 — Dotfiles

### What are Dotfiles?
Hidden config files starting with `.` — invisible to `ls`, visible with `ls -la`.

```bash
ls -la -d .*    # show dotfiles only
```

### Key Dotfiles

| File | Purpose |
|---|---|
| `.bash_profile` | Runs on login / new terminal — sets PATH, env vars |
| `.bashrc` | Runs every new bash shell |
| `.gitconfig` | Git user name, email, global settings |
| `.ssh/` | SSH key pairs for remote auth (GitHub, cloud) |
| `.vimrc` | vim editor configuration |

### source vs running a script
```bash
source ~/.bash_profile   # runs IN current shell — changes take effect immediately
./myscript.sh            # runs in child shell — changes do NOT come back
```

---

## A2.5 — Aliases & Functions

### Aliases
Simple text substitutions, defined in `.bashrc`. Not inherited by child processes.

```bash
alias l="ls -alFog"
alias path="echo $PATH | tr ':' '\n'"
alias gt="git status"
alias log="git log --oneline"
```

### Functions
Script blocks with logic and arguments. Also defined in `.bashrc`. Not inherited.

```bash
function greet() {
    echo "Hello, $1!"
}
greet Shotaro    # prints: Hello, Shotaro!
```

Functions "return" values by printing to stdout, captured with `$()`:
```bash
result=$(build_path ":" /bin /usr/bin /usr/local/bin)
echo $result    # /bin:/usr/bin:/usr/local/bin
```

| | Alias | Function |
|---|---|---|
| Complexity | Single command shortcut | Full script with logic |
| Arguments | No | Yes ($1, $2, ...) |
| Inherited by child | No | No |

---

## A3 — Java & Python Setup

### Java (OpenJDK 27 Temurin)
```bash
java --version      # runtime
javac --version     # compiler
javadoc --version   # documentation generator
jar --version       # archiver

javac HelloWorld.java   # compile → creates HelloWorld.class
java HelloWorld         # run → Hello, World!
```

### Python 3
```bash
python3 --version
pip3 --version

python3             # start interactive session
>>> print('Hello World')
>>> 2+3*4           # → 14
>>> exit()

python3 print_sys.py    # run a script
```

### Python 2 vs Python 3

| Topic | Python 2 | Python 3 |
|---|---|---|
| Print | `print "hello"` (statement) | `print("hello")` (function) |
| Integer division | `5/2 = 2` (truncates) | `5/2 = 2.5` (true division) |
| Default encoding | ASCII | UTF-8 |

---

## A4 — Git Setup

### Configure .gitconfig
```bash
git config --global user.name "Shotaro Miyazaki"
git config --global user.email "shmiyazaki@ebay.com"
git config --global core.ignorecase true
git config --global core.autocrlf false
git config --global core.eol lf
git config --global init.defaultBranch main
cat ~/.gitconfig
```

### Key Concepts

| Term | Meaning |
|---|---|
| Repository | `.git/` directory — stores all history |
| Commit | Snapshot of staged files with ID, author, timestamp, message |
| Branch | Named sequence of commits. HEAD → latest commit |
| Staging area | Files queued for next commit (`git add`) |
| Clean state | All changes committed, nothing pending |
| Dirty state | Uncommitted changes exist |

### Workflow
```bash
git init --initial-branch=main
git commit --allow-empty -m "root commit (empty)"
git tag root

git add .gitignore && git commit -m "add .gitignore"
git add HelloWorld.java && git commit -m "add HelloWorld.java"

git status
git log --oneline
git diff HEAD~1..HEAD --name-status
```

### .gitignore
```
*.class     # ignore compiled Java output
doc/        # ignore generated documentation
```

### Key Q&A
- **Where is the .git repo stored?** In `.git/` inside the project directory.
- **Can you alter a pushed commit?** Not safely — use `git revert` to undo without rewriting history.
- **Why not commit .class files?** They are generated — only source code belongs in git.
- **What is a dirty state?** Uncommitted changes exist. Clean it with `git add` + `git commit` or `git restore`.

---

## Storage Devices (Lecture Theory)

| Device | Type | Volatile? | Notes |
|---|---|---|---|
| RAM | Electronic | Yes | Fast, lost on power-off |
| HDD | Magnetic disk | No | Moving parts, slower seek |
| SSD | Flash (MOSFET) | No | Fast, no moving parts |
| CD-ROM | Optical | No | Read-only, laser |
| Punch cards | Paper | No | Hole = 1, no hole = 0. Historical. |

Modern SSDs use **floating gate transistors** to store electric charges. Interface: SATA, NVMe.

---

## Quick Validation Commands

```bash
# A2
uname -a && whoami && echo $HOME
echo $PATH | tr ':' '\n'
echo -e "Hello \033[31;1mWorld\033[0m"
ls -la $HOME | grep ' \.[a-z].*'

# A3
java --version && javac --version
java HelloWorld
python3 --version

# A4
cat ~/.gitconfig
git status
git log --oneline
```
