#!/usr/bin/env bash
# CS for Big Data — A1-A5 setup verification

PASS="✓"
FAIL="✗"
WARN="!"
ok=0
fail=0

check() {
  local label="$1"
  local result="$2"
  local expected="$3"
  if [[ -n "$result" ]]; then
    echo "  $PASS $label: $result"
    ((ok++))
  else
    echo "  $FAIL $label: $expected"
    ((fail++))
  fi
}

echo ""
echo "════════════════════════════════════════"
echo "  CS for Big Data — Setup Check A1–A5"
echo "════════════════════════════════════════"

# ── A1: Laptop / Shell ──────────────────────
echo ""
echo "A1: Laptop / Shell"

bash_ver=$(bash --version 2>/dev/null | head -1 | grep -o '[0-9]\+\.[0-9]\+\.[0-9]\+')
if [[ "${bash_ver%%.*}" -ge 5 ]] 2>/dev/null; then
  echo "  $PASS bash version: $bash_ver (5.x required)"
  ((ok++))
else
  echo "  $FAIL bash version: $bash_ver (need 5.x — run: brew install bash)"
  ((fail++))
fi

check "uname" "$(uname -s 2>/dev/null)" "uname not working"
check "whoami" "$(whoami 2>/dev/null)" "whoami not working"
check "\$HOME set" "$HOME" "\$HOME is empty"
check "realpath" "$(realpath . 2>/dev/null)" "realpath not found (brew install coreutils?)"

# ── A2: Terminal commands ────────────────────
echo ""
echo "A2: Terminal Commands"

check "ls works" "$(ls . 2>/dev/null | head -1)" "ls not working"
check "grep works" "$(echo 'hello world' | grep -o 'hello')" "grep not working"
check "wc works" "$(echo 'one two three' | wc -w | tr -d ' ')" "wc not working"
check "sed works" "$(echo 'abc' | sed 's/a/A/')" "sed not working"
check "pipes work" "$(echo -e 'a\nb\nc' | wc -l | tr -d ' ')" "pipes not working"

# ── A3: Java + Python ───────────────────────
echo ""
echo "A3: Java + Python"

java_ver=$(java -version 2>&1 | head -1 | grep -o '[0-9]\+' | head -1)
if [[ -n "$java_ver" ]]; then
  echo "  $PASS java: version $java_ver found"
  ((ok++))
else
  echo "  $FAIL java: not found (install Temurin OpenJDK)"
  ((fail++))
fi

javac_ver=$(javac -version 2>&1 | grep -o '[0-9]\+' | head -1)
check "javac (compiler)" "$javac_ver" "javac not found"

python_ver=$(python3 --version 2>/dev/null)
check "python3" "$python_ver" "python3 not found"

pip_ver=$(pip3 --version 2>/dev/null | cut -d' ' -f1-2)
check "pip3" "$pip_ver" "pip3 not found"

# ── A4: Git ─────────────────────────────────
echo ""
echo "A4: Git"

git_ver=$(git --version 2>/dev/null)
check "git installed" "$git_ver" "git not found"

git_name=$(git config --global user.name 2>/dev/null)
check "git user.name" "$git_name" "not set (run: git config --global user.name 'Your Name')"

git_email=$(git config --global user.email 2>/dev/null)
check "git user.email" "$git_email" "not set (run: git config --global user.email 'you@example.com')"

git_default=$(git config --global init.defaultBranch 2>/dev/null)
if [[ "$git_default" == "main" ]]; then
  echo "  $PASS git defaultBranch: main"
  ((ok++))
else
  echo "  $WARN git defaultBranch: '${git_default:-not set}' (recommend: main)"
fi

# ── A5: VSCode ───────────────────────────────
echo ""
echo "A5: VSCode"

code_ver=$(code --version 2>/dev/null | head -1)
check "VSCode (code command)" "$code_ver" "not found — open VSCode → Cmd+Shift+P → 'Shell Command: Install code'"

# ── Summary ──────────────────────────────────
echo ""
echo "════════════════════════════════════════"
echo "  Result: $ok passed, $fail failed"
if [[ $fail -eq 0 ]]; then
  echo "  All checks passed — ready to sign off!"
else
  echo "  Fix the $FAIL items above and re-run this script."
fi
echo "════════════════════════════════════════"
echo ""
