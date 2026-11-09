# CS for Big Data — Week 6 Lecture Notes
**BHT Berlin | WS 2026/27 | Nov 9, 2026**

---

## Topics Covered
Pioneers of computer science and mathematics (1900s–1980s) whose foundational work became the infrastructure of the modern internet — without knowing it.

---

## Kurt Gödel — Incompleteness Theorems (1931)

**Who:** Austrian logician and mathematician.

**What he proved:** Any sufficiently powerful formal mathematical system contains true statements that *cannot be proven* within that system. No system can prove its own consistency.

**Why it matters:**
- Shattered the dream of a complete, provably consistent foundation for all mathematics (Hilbert's programme)
- Showed there are *fundamental limits* to what formal reasoning can achieve
- Directly influenced Turing — if math has limits, what about computation?

> "There are things that are true but unprovable." — the core shock of the theorem

---

## Alan Turing — Computation & the Entscheidungsproblem (1936)

**Who:** British mathematician, logician, WWII codebreaker.

### The Entscheidungsproblem
Hilbert asked: *Is there an algorithm that can decide whether any mathematical statement is true or false?*

Turing's answer (1936): **No.** He proved this by defining the *Turing Machine* — an abstract model of computation — and showing that the **Halting Problem** is undecidable: no algorithm can determine in advance whether an arbitrary program will ever stop running.

This defined the limits of computation before computers existed.

### WWII — Enigma codebreaker
Turing led the team at Bletchley Park that cracked the German Enigma cipher. He designed the **Bombe** machine that mechanically broke Enigma-encrypted messages daily.

Estimated to have shortened WWII by 2–4 years. Churchill called it "the secret weapon."

### Legacy
- Invented the theoretical basis of all computers (Turing Machine = what a computer is)
- Turing Test: can a machine think? (1950)
- The ACM Turing Award — the Nobel Prize of computer science — is named after him

---

## Niklaus Wirth — Structured Programming & Pascal (1970s)

**Who:** Swiss computer scientist. Turing Award 1984.

**What he built:**
- Designed the **Pascal** programming language (1970) — clean, structured, educational
- Championed *structured programming*: replace uncontrolled `goto` jumps with loops, functions, and conditionals
- Wrote **"Algorithms + Data Structures = Programs"** — a foundational textbook

**Wirth's Law:** "Software is getting slower more rapidly than hardware becomes faster."

(Still true — your phone is 1000× faster than a 1990s PC but apps still feel slow.)

**Connection to today:** Every modern programming language — Python, Java, C — descends from the structured programming principles Wirth helped establish.

---

## Rivest, Shamir, Adleman — RSA Encryption (1977)

**Who:** Ron Rivest (MIT), Adi Shamir (Weizmann Institute), Leonard Adleman (USC). Turing Award 2002.

**What they invented:** **RSA** — the first practical *public-key cryptography* system.

### The core idea
Before RSA, secure communication required sharing a secret key in advance — a chicken-and-egg problem over open networks.

RSA solved this with *asymmetric keys*:
- **Public key:** anyone can use it to encrypt a message to you
- **Private key:** only you can decrypt it

The security relies on a simple mathematical fact: multiplying two large primes is easy, but factoring the result back into those primes is computationally infeasible (with current hardware).

```
p = 61,  q = 53          → n = p × q = 3233   (easy)
Given 3233, find p and q → hard (for huge numbers, practically impossible)
```

### Why it matters for the internet
- Every HTTPS connection (the padlock in your browser) uses RSA or a descendant
- Online banking, email encryption, SSH login — all built on this 1977 paper
- Without RSA, there is no secure internet, no e-commerce, no cloud

---

## Vint Cerf & Bob Kahn — TCP/IP (1974)

**Who:** Vinton Cerf (Stanford/Google) and Robert Kahn (DARPA). Turing Award 2004.

**What they invented:** **TCP/IP** — the communication protocol that became the internet.

### The problem they solved
ARPANET (1969) could connect a few universities. But how do you connect *different* networks — different hardware, different software, different countries — into one seamless global network?

Their 1974 paper "A Protocol for Packet Network Intercommunication" defined TCP/IP:

| Layer | Protocol | What it does |
|---|---|---|
| Transport | **TCP** | Breaks data into packets, reassembles them, ensures delivery |
| Network | **IP** | Routes packets across networks to the right address |

### How data travels
Every time you load a webpage:
1. Your request is broken into small **packets**
2. Each packet is routed independently across the internet (IP)
3. They arrive at the server possibly out of order
4. TCP reassembles them in the correct order
5. The response travels back the same way

### Why it matters
TCP/IP is not owned by anyone. It's an open standard. That's why the internet could grow globally — anyone could connect any network to it.

> "We didn't know we were building the internet" — Vint Cerf, later

---

## The Irony — What They Built vs. What It Became

| Pioneer | What they built | What it powers today |
|---|---|---|
| Gödel | Limits of formal proof | Theoretical basis of all computation |
| Turing | Abstract computation model, encryption | Every computer, every secure connection |
| Wirth | Structured programming, Pascal | Every modern programming language |
| RSA trio | Public-key cryptography | HTTPS, banking, every login screen |
| Cerf & Kahn | Packet-switching internet | TikTok, X/Twitter, Reddit, YouTube |

None of them imagined their work would eventually carry billions of cat videos, political arguments, and 15-second dance clips. Turing was solving a pure logic problem. Cerf and Kahn were trying to connect four universities. RSA was a mathematical curiosity.

The internet as a medium for human communication — the good and the dumb — was an emergent property nobody planned.

---

## Key Concept: The ACM Turing Award

The **ACM Turing Award** is the highest honour in computer science — the equivalent of a Nobel Prize. Awarded annually since 1966 to individuals who made major contributions to computing. Named after Alan Turing. Prize: $1 million (funded by Google since 2014).

All the figures in this lecture except Gödel (who died in 1978, before some of their work was done) received or would have received it.
