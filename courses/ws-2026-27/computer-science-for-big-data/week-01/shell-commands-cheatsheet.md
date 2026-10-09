# Basic Shell Commands Cheat Sheet

## Navigation
| Command | What it does | Example |
|---|---|---|
| `pwd` | print current directory | `pwd` |
| `cd ~` | go to home directory | `cd ~` |
| `cd folder` | enter a folder | `cd Downloads` |
| `cd ..` | go up one level | `cd ..` |
| `ls` | list files | `ls` |
| `ls -la` | list all files with details + hidden | `ls -la` |
| `realpath .` | show absolute path of current location | `realpath .` |

## Files & Folders
| Command | What it does | Example |
|---|---|---|
| `mkdir folder` | create a folder | `mkdir myproject` |
| `touch file` | create an empty file | `touch notes.txt` |
| `cat file` | print file contents to terminal | `cat notes.txt` |
| `cp src dst` | copy a file | `cp file.txt backup.txt` |
| `mv old new` | move or rename a file | `mv old.txt new.txt` |
| `rm file` | delete a file | `rm file.txt` |
| `rm -rf folder` | delete a folder and everything in it (careful!) | `rm -rf tmp/` |

## Text & Output
| Command | What it does | Example |
|---|---|---|
| `echo "text"` | print text to terminal | `echo "hello"` |
| `echo $VAR` | print value of a variable | `echo $HOME` |
| `cat file` | print file contents | `cat readme.txt` |
| `grep "word" file` | search for text in a file | `grep "error" log.txt` |
| `wc -l` | count lines | `ls -la \| wc -l` |
| `sed 's/old/new/'` | replace text | `echo "hello world" \| sed 's/world/bash/'` |

## Pipes & Redirection
| Symbol | What it does | Example |
|---|---|---|
| `\|` | pipe: send output into next command | `ls -la \| wc -l` |
| `>` | write output to file (overwrites) | `echo "hi" > file.txt` |
| `>>` | append output to file | `echo "hi" >> file.txt` |

## System Info
| Command | What it does | Example |
|---|---|---|
| `uname -a` | OS and kernel info | `uname -a` |
| `whoami` | current username | `whoami` |
| `echo $SHELL` | which shell is running | `echo $SHELL` |
| `which program` | where a program is installed | `which bash` |

## Permissions
| Command | What it does | Example |
|---|---|---|
| `chmod 755 file` | set file permissions | `chmod 755 script.sh` |
| `sudo command` | run as administrator | `sudo tee -a /etc/shells` |

**Permission numbers:** each digit = owner / group / everyone
- `4` = read, `2` = write, `1` = execute
- `7` = 4+2+1 = all, `6` = 4+2 = read+write, `5` = 4+1 = read+execute
- `777` = full for everyone, `755` = full for owner, read+execute for others

## Package Management
| Command | What it does | Example |
|---|---|---|
| `brew install X` | install software (macOS) | `brew install bash` |
| `brew list` | list installed packages | `brew list` |
| `apt install X` | install software (Linux/Ubuntu) | `apt install git` |

## Git
| Command | What it does |
|---|---|
| `git status` | see what changed |
| `git pull` | download latest from remote → local |
| `git add .` | stage all changes |
| `git commit -m "msg"` | save a snapshot with a message |
| `git push` | upload local commits → remote |
| `git log` | see commit history |
| `git clone URL` | download a repo |

## Java
| Command | What it does |
|---|---|
| `javac File.java` | compile Java source to bytecode |
| `java ClassName` | run compiled Java class |
| `java --version` | check Java version |

## Shell Syntax (Quotes, $, Brackets)

| Syntax | Meaning | Example |
|---|---|---|
| `"..."` | string — variables expand inside | `echo "home is $HOME"` → `home is /Users/shmiyazaki` |
| `'...'` | string — everything literal, no variable expansion | `echo '$HOME'` → `$HOME` |
| `$VAR` | get the value of a variable | `echo $SHELL` → `/opt/homebrew/bin/bash` |
| `$(...)` | run a command and use its output as a value | `echo "I am $(whoami)"` → `I am shmiyazaki` |
| `[...]` | condition check used in if statements | `if [ $USER = "shmiyazaki" ]; then ...` |

**Key distinction — single vs double quotes:**
```bash
echo "my home is $HOME"   # → my home is /Users/shmiyazaki  (variable expanded)
echo 'my home is $HOME'   # → my home is $HOME              (literal, no expansion)
```

**`$` always means "give me the value":**
```bash
NAME="Shotaro"
echo $NAME        # → Shotaro
echo "$NAME"      # → Shotaro  (same, double quotes still expand)
echo '$NAME'      # → $NAME    (single quotes block it)
```

---

## Key Concepts
- **echo** — prints text or variable values to the terminal. `echo "hello"` prints hello. `echo $HOME` prints your home path. Used constantly in scripts to show output or debug variable values.
- **Terminal** — the window you type in
- **Shell** — the program interpreting your commands (bash, zsh)
- **bash vs zsh** — both are shells; bash is the Linux standard, zsh is macOS default since 2019. This course uses bash.
- **Pipe (`|`)** — chains commands; output of left becomes input of right
