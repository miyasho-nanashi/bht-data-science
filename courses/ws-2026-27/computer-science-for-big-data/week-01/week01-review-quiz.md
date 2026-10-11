# CS for Big Data — Week 1 Review Quiz
**Course:** Computer Science for Big Data | BHT Berlin WiSe 2026/27

---

## Q1 — Terminal vs Shell vs Bash

What is the difference between Terminal, Shell, and Bash?

**Answer:**
- **Terminal** — the window/app you type into. Just displays text. Examples: macOS Terminal, iTerm2. Like the screen on an ATM.
- **Shell** — the program running inside the terminal that reads and executes your commands. Examples: bash, zsh.
- **Bash** — one specific shell (Bourne Again Shell). The Linux standard. This course uses it so commands match real server behavior.

---

## Q2 — Command meanings

What does each command do?

```bash
ls -la
pwd
whoami
uname -a
echo $HOME
realpath .
```

**Answers:**
- `ls -la` — list all files including hidden (`.` files), long format showing permissions, size, date
- `pwd` — print current working directory (where you are)
- `whoami` — print your username
- `uname -a` — OS and kernel info (name, version, architecture — not hardware specs)
- `echo $HOME` — print your home directory path
- `realpath .` — print the full absolute path of your current location

---

## Q3 — Pipes

What does this do step by step?

```bash
ls -la | wc -l
```

**Answer:**
- `ls -la` lists all files (one per line)
- `|` pipes that output into the next command
- `wc -l` counts the lines
- Result = number of files in the directory (including `.` and `..` entries)

`wc` = word count. `-l` = count lines only.

---

## Q4 — Single vs Double Quotes

What is the output of each?

```bash
echo "my shell is $SHELL"
echo 'my shell is $SHELL'
```

**Answer:**
```
my shell is /opt/homebrew/bin/bash    ← double quotes: variables expand
my shell is $SHELL                    ← single quotes: everything literal, no expansion
```

**Rule:** Single quotes = what you see is what you get, no magic. Double quotes allow variable substitution.

---

## Q5 — grep and sed

You have `log.txt` with 1000 lines.

a) Count how many lines contain the word "error"
b) Replace every "error" with "warning" and print the result

**Answers:**
```bash
# a)
grep "error" log.txt | wc -l

# b)
sed 's/error/warning/' log.txt
```

- `grep "word" file` — finds and prints all lines containing "word"
- `sed 's/old/new/' file` — substitutes text and prints result (does not modify the file unless you add `-i`)

---

## Q6 — File Permissions

What do these mean?

```bash
chmod 755
chmod 644
chmod 777
```

**Answer:**

Digits = owner / group / everyone. Each digit is a sum: `4`=read, `2`=write, `1`=execute.

| chmod | Owner | Group | Everyone | Typical use |
|---|---|---|---|---|
| `755` | 7=rwx (all) | 5=r-x (read+execute) | 5=r-x | Scripts — owner edits, others can run |
| `644` | 6=rw- (read+write) | 4=r-- (read only) | 4=r-- | Files — owner edits, others read only |
| `777` | 7=rwx | 7=rwx | 7=rwx | Everyone can do everything — security risk, avoid |

Key difference between 755 and 777: `777` gives **write** to group and everyone. `755` does not.

---

## Q7 — Append vs Overwrite

What is the difference?

```bash
echo "line 1" > file.txt
echo "line 2" >> file.txt
```

**Answer:**
- `>` **overwrites** — replaces all existing content. Old content is gone.
- `>>` **appends** — adds to the end, existing content stays.

Getting these mixed up is how files get accidentally destroyed.

---

## Q8 — cd navigation

You are in `/Users/shmiyazaki/Downloads`. Where does each take you?

```bash
cd ..
cd ~
cd /Users/shmiyazaki/BHT\ Master
```

**Answer:**
- `cd ..` → `/Users/shmiyazaki` (up one level)
- `cd ~` → `/Users/shmiyazaki` (~ = your home directory, not /Users)
- `cd /Users/shmiyazaki/BHT\ Master` → `/Users/shmiyazaki/BHT Master` (backslash escapes the space)

---

## Q9 — Command Substitution $( )

What does `$( )` do? What is the output?

```bash
echo "Today I am logged in as $(whoami)"
```

**Answer:**
`$( )` runs a command and inserts its output as a value inline. Not declaring a variable — executing a command and substituting the result.

Output: `Today I am logged in as shmiyazaki`

Bash runs `whoami` first → gets `shmiyazaki` → substitutes it into the string.

---

## Q10 — Putting it together

Write commands to:

a) Create folder `week-02` in current directory
b) Create empty file `notes.txt` inside `week-02`
c) Write `"week 2 started"` into `notes.txt`
d) Print the contents of `notes.txt`

**Answers:**
```bash
mkdir week-02
touch week-02/notes.txt
echo "week 2 started" > week-02/notes.txt
cat week-02/notes.txt
```

---

## Q11 — rm -rf

What does `rm -rf` do and why is it dangerous?

**Answer:**
- `rm` = remove, `-r` = recursive (into all subfolders), `-f` = force (no confirmation, no errors)
- Deletes everything silently — no undo, no recycle bin
- `rm -rf /` would attempt to delete the entire system
- Never run without being absolutely certain of the path

---

## Commands to drill (come up constantly)

```bash
grep "word" file.txt | wc -l    # count matching lines
sed 's/old/new/' file.txt       # substitute text
echo "text" >> file.txt         # append to file
echo "$(whoami)"                # command substitution
touch filename                  # create empty file
cat filename                    # print file contents
```
