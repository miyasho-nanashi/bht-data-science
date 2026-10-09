# Computer Science for Big Data — Week 1 Lecture Notes
**Course:** Computer Science for Big Data, 1st Semester Data Science Master
**Institution:** Berlin University of Applied Sciences (BHT)
**Semester:** WS 2026/27
**Repo:** https://github.com/sgra64/a15-setup

---

## Course Structure

5 graded setup assignments (A1–A5), 3 points each = **15 points total**.
Each assignment is demonstrated live in class and signed off on a list — no file submission.

---

## Assignments

### A1 — Laptop Setup ✓
Install and configure the base development environment.

**Mac checklist:**
- Homebrew (package manager)
- git, Docker, VS Code, coreutils
- Switch default shell from zsh to **bash** (Homebrew bash, not macOS system bash 3.2)

**How to switch to Homebrew bash:**
```bash
brew install bash
echo "/opt/homebrew/bin/bash" | sudo tee -a /etc/shells
chsh -s /opt/homebrew/bin/bash
```

**Add to `~/.bash_profile`:**
```bash
export PATH="/opt/homebrew/bin:$PATH"
export LANG="en_US.UTF-8"
export LC_ALL="en_US.UTF-8"
```

**Verify:**
```bash
echo $SHELL       # /opt/homebrew/bin/bash
which bash        # /opt/homebrew/bin/bash
bash --version    # GNU bash, version 5.3.x
```

**Installed versions (as of 2026-10-09):**
- Homebrew 7.0.8
- git 2.54.0
- Docker 29.8.2
- VS Code 1.141.0
- coreutils 9.12
- bash 5.3.20

---

### A2 — Understanding the Terminal ✓
Basic Unix/bash shell commands.

```bash
uname -a          # OS and kernel info
whoami            # current user
echo $HOME        # home directory path
ls -la            # list files (long format, including hidden)
realpath .        # absolute path of current directory

# Pipe examples
ls -la | wc -l                        # count lines
echo "hello world" | sed 's/world/bash/'   # text substitution
```

**What are these commands?**
These are called **Unix shell commands** (or **bash commands**). They are programs that come with Unix/Linux/macOS. The shell (bash) runs them. They are not a separate language — they are just small programs you call from the terminal. Pipes (`|`) chain them: output of one becomes input of the next.

---

### A3 — Java Setup ✓
Install Java SDK and compile/run a HelloWorld program.

**Installed:** OpenJDK 27 (Temurin-27+35) — course says Java 25 LTS, but 27 works fine.

**Verify:**
```bash
java --version      # openjdk 27
javac --version     # javac 27
javadoc --version   # javadoc 27
jar --version       # jar 27
```

**HelloWorld exercise:**
```bash
mkdir -p ~/workspaces/hello-world
# create HelloWorld.java with main() that prints "Hello, World!"
cd ~/workspaces/hello-world
javac HelloWorld.java    # compile → produces HelloWorld.class
java HelloWorld          # run → Hello, World!
```

File lives at: `~/workspaces/hello-world/HelloWorld.java`

---

### A4 — Git Setup ✓
Git already configured with:
- `user.name`: Shotaro Miyazaki
- `user.email`: shmiyazaki@ebay.com
- Version: git 2.54.0

---

### A5 — VS Code Setup ✓
VS Code 1.141.0 installed. Open from terminal with `code .`

---

## Status: All 5 assignments complete — 15/15 points (sign off in class)

---

## Key Concepts

**Shell / Bash / Terminal — what's the difference?**
- **Terminal**: the window/app you type into (e.g., macOS Terminal, iTerm2)
- **Shell**: the program running inside the terminal that interprets your commands (bash, zsh, etc.)
- **Bash**: one specific shell (Bourne Again Shell). The standard on Linux and what this course uses.
- **Unix commands**: small programs like `ls`, `grep`, `wc`, `sed` that bash can run. They work the same on Linux and macOS.

**Why bash over zsh?**
macOS defaults to zsh since Catalina, but Linux servers almost universally use bash. The course uses bash so behavior matches what you'd see on a real server.
