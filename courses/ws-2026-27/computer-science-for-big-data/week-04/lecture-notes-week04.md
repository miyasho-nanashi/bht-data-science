# CS for Big Data — Week 4 Lecture Notes
**BHT Berlin | WS 2026/27 | Oct 26, 2026**

---

## Topics Covered
- A5: VSCode Setup
- Character Encoding (UTF-8, LF)
- Containers: Docker & Kubernetes
- Python Dev Container on VSCode

---

## A5 — VSCode Setup

### Starting VSCode from the Terminal
```bash
cd ~/workspaces/hello-world
code .          # opens VSCode in the current directory
```
VSCode opens the project and detects `.devcontainer/` automatically.

### System-wide Settings (`~/Library/Application Support/Code/User/settings.json`)
```json
{
    "files.autoSave": "afterDelay",
    "files.autoSaveDelay": 800,
    "files.eol": "\n"
}
```
- `autoSave` — saves files automatically after 800ms; prevents losing work
- `files.eol: "\n"` — enforces Unix line endings (LF) instead of Windows CRLF

### Key Bindings (`keybindings.json`)
```json
[
    { "key": "ctrl+t ctrl+d", "command": "workbench.action.terminal.moveIntoNewWindow" },
    { "key": "ctrl+t ctrl+a", "command": "workbench.action.terminal.moveToTerminalPanel" }
]
```
- `Ctrl+T Ctrl+D` — detach integrated terminal into its own window
- `Ctrl+T Ctrl+A` — re-attach terminal back into VSCode panel

### Validation Checklist
- Status bar shows **UTF-8** and **LF** (not CRLF)
- `code .` launches VSCode from terminal
- Dev container connected (bottom-left corner shows container name)
- Terminal detach/attach key bindings work

---

## Character Encoding

### Why Encoding Matters
A file is just bytes. Encoding is the agreement on what those bytes mean as characters.

| Encoding | Characters | Bytes/char | Year |
|---|---|---|---|
| ASCII | 128 (English only) | 1 | 1963 |
| UTF-8 | 1.1 million+ (all scripts) | 1–4 (variable) | 1992 |

UTF-8 is backwards-compatible with ASCII — any ASCII file is valid UTF-8.

### Line Endings
| System | Line ending | Bytes |
|---|---|---|
| Unix / Mac / Linux | LF (`\n`) | 1 byte |
| Windows | CRLF (`\r\n`) | 2 bytes |

Mixed line endings cause invisible bugs in scripts and git diffs. Always use LF for code.

### VSCode Status Bar
The bottom-right of VSCode shows the current file's encoding and line ending. Click either to change it.

---

## Containers: Docker & Kubernetes

### The Problem Containers Solve
> "It works on my machine."

Software depends on specific OS versions, library versions, runtime versions. Without containers, the same code behaves differently on different machines.

**Example:** A Python script using scikit-learn 1.3 may produce different results on scikit-learn 1.5. A Java HelloWorld compiled with JDK 25 may not run on JRE 17.

### What is a Container?
A container is an **isolated, self-contained unit** that packages:
- The application code
- The runtime (Python, Java, Node.js…)
- All dependencies and libraries
- OS-level configuration

Containers share the host OS kernel but are isolated from each other and from the host.

### Container vs Virtual Machine
| | Virtual Machine | Container |
|---|---|---|
| Includes | Full OS + kernel | App + dependencies only |
| Size | GBs | MBs |
| Start time | Minutes | Seconds |
| Isolation | Strong | Process-level |

### Docker
Docker is the most popular tool for building and running containers.

| Concept | Meaning |
|---|---|
| **Image** | Read-only blueprint — like a class definition |
| **Container** | Running instance of an image — like an object |
| **Dockerfile** | Script that defines how to build an image |
| **Docker Hub** | Public registry of pre-built images |

```dockerfile
FROM python:3.12-slim          # base image from Docker Hub
WORKDIR /workspace             # set working directory
RUN apt-get install -y git     # install additional tools
RUN pip install --upgrade pip  # upgrade pip
```

Key Dockerfile instructions:
- `FROM` — which base image to start from
- `ENV` — set environment variables
- `WORKDIR` — set the working directory inside the container
- `RUN` — execute a shell command during build

### Why Docker Was an Important Invention
Before Docker (pre-2013), deploying software meant:
1. Manually configuring each server
2. "Dependency hell" — conflicting library versions
3. No guarantee dev environment matched production

Docker (2013) made containers easy to use for everyone — one `Dockerfile` describes the entire environment, reproducibly, on any machine.

### Kubernetes
Kubernetes (K8s) is an **orchestration system** for running many containers at scale.

| Docker | Kubernetes |
|---|---|
| Runs one container | Manages thousands of containers |
| Single machine | Across a cluster of machines |
| Manual restart on failure | Auto-restarts failed containers |
| Manual scaling | Auto-scales based on load |

**Real-world example:** At eBay or AWS, a fraud detection service might run as 50 container instances behind a load balancer. Kubernetes automatically restarts any that crash, and scales up to 100 during peak traffic — all without manual intervention.

---

## VSCode Dev Container

### What is a Dev Container?
A dev container is a Docker container configured specifically for development. VSCode connects to it — all editing, compiling, and running happens inside the container, but the IDE experience feels local.

File `.devcontainer/devcontainer.json` defines the container:
```json
{
    "name": "Python Light-Dev",
    "build": { "dockerfile": "Dockerfile" },
    "workspaceMount": "source=${localWorkspaceFolder},target=/workspace,type=bind",
    "workspaceFolder": "/workspace"
}
```

### Java Dev Container Setup
```bash
cd ~/workspaces/hello-world
code .   # VSCode detects .devcontainer/ → prompts "Reopen in Container"
```
- Image: `eclipse-temurin:25-jdk` (pulled from Docker Hub)
- Inside container: `javac HelloWorld.java && java HelloWorld`
- Terminal prompt shows container hostname: `root@ed171a40bdcc`

### Python Dev Container Setup
```bash
cd ~/workspaces/py-fun
code .   # same prompt → Reopen in Container
```
- Built from `Dockerfile` using `python:3.12-slim` base image
- `make install` installs Python dependencies from `requirements.txt`
- `make run` runs the project

### Validation
Inside the container terminal:
```bash
uname -a        # shows Linux + container hostname
python3 --version
make run        # runs the project
```
The container hostname (e.g. `root@e3ec511a8009`) proves code is running inside Docker.

---

## Key Q&A

**Why use containers instead of just installing Python locally?**
Containers pin exact versions. The professor's container has Python 3.12 — everyone gets Python 3.12, not whatever version happens to be on their laptop.

**What happens when you rebuild a container?**
Everything installed manually (e.g. `apt-get install make`) is lost. Permanent additions must go in the `Dockerfile` so they survive rebuilds.

**Difference between Docker image and container?**
Image = blueprint (like a class). Container = running instance (like an object). Multiple containers can run from the same image.

**What is Kubernetes used for?**
Running and managing many containers across many machines — auto-scaling, auto-healing, load balancing. Docker runs one container; Kubernetes orchestrates thousands.
