# CS for Big Data — Week 2: Frontiers in Computing (Part 1)
**BHT Berlin | WS 2026/27 | Prof. Dr.-Ing. Sven Graupner | Oct 12, 2026**

---

## Overview

This lecture zooms out to ask: **what are the physical limits of computing?** And why does Big Data require fundamentally new approaches rather than just "bigger computers"?

Four sections:
1. Physics and Computing — how small can we go?
2. Information, Data, Entropy — how is data actually encoded?
3. Dimensions of Data and Processing — how fast is data growing vs. compute capacity?
4. Limits of Mathematics — numbers so big they break intuition

---

## 1. Physics and Computing

### The core question

Computers are built on transistors (switches). The industry has been driven by **miniaturization** — more transistors per chip = more compute power.

But the physical world has limits. How small can a transistor get?

### 1.1 Physical Scales — the prefix table

| Prefix | Symbol | Scale |
|--------|--------|-------|
| Kilo | k | 10³ |
| Mega | M | 10⁶ |
| Giga | G | 10⁹ |
| Tera | T | 10¹² |
| Peta | P | 10¹⁵ |
| Exa | E | 10¹⁸ |
| Zetta | Z | 10²¹ |
| Yotta | Y | 10²⁴ |
| Nano | n | 10⁻⁹ |
| Pico | p | 10⁻¹² |
| Femto | f | 10⁻¹⁵ |

**Why this matters for Big Data:** When we talk about Petabytes or Exabytes of data, these prefixes are the language. YouTube ~23 TB/day. Google processes ~20 PB/day. Walmart POS: ~2.2 PB/day.

### 1.2 Smallest objects we know

| Object | Size |
|--------|------|
| Atom | ~10⁻¹⁰ m (0.1 nm) |
| Photon | ~10⁻¹² m |
| Nucleus | ~10⁻¹⁴ m |
| Proton/Neutron | ~10⁻¹⁵ m |
| Electron | ~10⁻¹² m (3 pm) |
| Quark | ~10⁻¹⁷ to 10⁻¹⁸ m |

Span: Quark (10⁻¹⁷ m) → Observable Universe (8.798 × 10²⁶ m)

### 1.3 Quantum Scales — where we are with transistors

| Component | Size |
|-----------|------|
| Visible light wavelength | 400–700 nm |
| Modern transistor | 3–20 nm |
| Atom | ~100 pm (10⁻¹⁰ m) |
| Electron | ~3 pm |
| Neutron | ~1 fm (10⁻¹⁵ m) |

**Quantum mechanics kicks in below ~3nm.** Current best process: **3 nm** (TSMC/Samsung). Transistors are now approaching atomic scale.

**Quantum computing** uses quantum properties (superposition, entanglement) that only apply at these tiny scales — this is why it's a fundamentally different paradigm.

### 1.4 Computers and Physics — the ceiling

- Earth has ~1.92 × 10⁴⁹ silicon atoms
- At ~200 Si atoms per transistor → ~10⁴⁷ possible transistors
- Modern CPU: ~10¹¹ transistors → could make 10³⁶ CPUs from all Earth's silicon
- 1 GB RAM: ~10¹⁰ transistors → could make 10³⁷ GB = **10³¹ petabytes** of RAM from all silicon

**Conclusion:** There are hard physical limits. We cannot build an infinite amount of compute. This is why we need clever distributed systems, not just more hardware.

### 1.5 Data Storage Physics

Evolution of storage media:
- Punch cards → magnetic tape → hard disks → SSDs

**Blu-ray disc** stores ~25GB/layer. The laser pit size is ~150nm. An atom is ~0.1nm.
- We're ~4 orders of magnitude above atomic scale → room to grow
- Theoretical maximum: if 1 pit = 1 atom → ~250 TB per 12cm disc

**5D storage** (experimental): molecule-sized nanostructures in silica glass. Uses birefringence to store 8 bits per pit (adds polarization and direction as extra dimensions). Far from mass market.

---

## 2. Information, Data, Entropy

### The key distinction

**Information** = a concept/idea that conveys meaning. Requires a subject (reader/interpreter) to exist. No subject → no information.

**Data** = an encoding of information on a physical medium, suitable for storage, transfer, processing.

```
Information → encoding → Data [physical medium] → decoding → Information
```

### 2.1 Shannon Entropy

**Entropy** measures information density in a coding scheme.

Example: A byte can represent 2⁸ = 256 states. Alphanumeric chars (26+26+10 = 62) use only 62/256 = **24.2% of byte capacity** → low entropy. Most of the byte's capacity is wasted.

### 2.2 Encoding Text

**ASCII** (1960): 1 byte per character, 127 standard characters (0–31 control, 32–127 printable). Extended ASCII adds 128–255 = 256 total.

**Unicode** (1991): Standardizes all "artefacts used in digital writing" — characters, symbols, fonts. ~155,000 code points defined (Unicode 16.0, 2024).

**UTF-8**: Variable-width encoding (1–4 bytes per character). Most common on the web.
- 1 byte: standard ASCII range
- 2 bytes: lead byte starts with `110`
- 3 bytes: lead byte starts with `1110` (covers most languages including €)
- 4 bytes: lead byte starts with `11110`

Example — Euro sign (€) in UTF-8: `0xE2 0x82 0xAC`

### 2.3 Encoding Integers

**Binary** numbers use base 2: digits are 0 or 1.

Sizes: `int8` (8-bit), `int16`, `int32`, `int64`, `int128`

**Unsigned 8-bit:** 0 to 255 (2⁸ − 1)
**Signed 8-bit (two's complement):** −128 to +127

Binary `1100 0110`:
- As unsigned: 128+64+4+2 = **198**
- As signed (MSB=1 means negative): **−58** (two's complement)

**Endianness:** byte ordering in multi-byte integers
- **Big endian:** most significant byte first (Motorola, IBM mainframes)
- **Little endian:** least significant byte first (Intel x86, ARM)

### 2.4 Encoding Real Numbers (IEEE 754)

**32-bit float (single precision):** 1 sign + 8 exponent + 23 mantissa bits
- Range: ~1.8 × 10⁻³⁸ to 3.4 × 10³⁸

**64-bit float (double precision):** 1 sign + 11 exponent + 52 mantissa bits
- Range: ~2.23 × 10⁻³⁰⁸ to 1.8 × 10³⁰⁸

### 2.5 Quantum Encoding — Qubits

**Classical bit:** either 0 or 1. n bits represent **one** of 2ⁿ states.

**Qubit (Quantum bit):** a probability between [0, 1]. Due to superposition, n qubits represent **all 2ⁿ states simultaneously**.

Quantum functions apply to all combinations at the same time — no sequential enumeration.

> A 3 GHz 64-bit CPU takes ~400 years to enumerate 2⁶⁴ states. A quantum computer with 64 qubits can evaluate all of them at once.

---

## 3. Dimensions of Data and Processing

### 3.1 Compute capacity growth (single system)

| Year | CPU Cores | RAM |
|------|-----------|-----|
| 1980 | 1 core | 16 KB |
| 1990 | 1 core | 640 KB |
| 2000 | 1 core | 64 MB |
| 2010 | 4 cores | 4 GB |
| 2020 | 16 cores | 16 GB |
| 2030 (est.) | 64 cores | 64 GB |

LAN bandwidth: 10 Mbps (1987) → 100 Gbps (2020). **10,000× increase in 33 years.**

### 3.2 Data Growth

Pre-2000: Structured data dominated. SQL/RDBMS in Data Warehouses. Business Intelligence = main form of data science.

Post-2000: **Explosion of unstructured data** (images, video, logs, text, sensor data). NoSQL emerged to handle it.

Real-world data volumes:
| Source | Volume |
|--------|--------|
| YouTube uploads | ~23 TB/day |
| Google processing | ~20 PB/day |
| Walmart POS | ~2.2 PB/day |
| All video on Earth | ~420 PB/day |

**Why this matters:** Compute capacity grew ~10,000×. Data volume grew orders of magnitude faster. You cannot just buy a bigger server — you need distributed systems. This is the fundamental motivation for Big Data infrastructure.

---

## 4. Limits of Mathematics — Biggest and Smallest Numbers

### 4.1 Googol

**Googol = 10¹⁰⁰** — coined 1920 by 9-year-old Milton Sirotta.

"Big enough to describe the physical universe" — there are ~10⁷⁸ to 10⁸² atoms in the known universe.

- 1 Googol ≈ 70! (factorial of 70)
- **Googolplex** = 10^(googol) = 10^(10^100)

> Legend: "Google" is a misspelling of "Googol."

### 4.2 Largest known Prime Number

2^74,207,281 − 1 (a Mersenne prime). The number itself fills **four printed volumes**.

### 4.3 Graham's Number — g63

Defined using the **up-arrow notation** (Knuth's arrows):

- `↑` = exponentiation: 3↑4 = 3⁴ = 81
- `↑↑` = tetration (repeated exponentiation): 3↑↑4 = 3^(3^(3^3)) = 7,625,597,484,987
- `↑↑↑` = pentation: repeated tetration
- g63 = 3 ↑↑↑...↑↑↑ 3 (62 arrows)

Graham's number is **the largest specific positive integer ever used in a published mathematical proof** (Guinness Book of Records, 1980).

### 4.4 TREE(n)

A function from combinatorics (graph theory):
- TREE(1) = 1
- TREE(2) = 3
- **TREE(3) > Graham's number** — incomprehensibly larger

### 4.5 Infinity

Infinity does not exist in the physical world — only as a mathematical concept. The physical universe is **finite** (bounded at scales 10⁻¹⁵ to 10⁸⁰ meters).

---

## Summary

| Concept | Key fact |
|---------|----------|
| Transistor size | ~3nm today, atom is ~0.1nm — nearly at the physical limit |
| Silicon limit | All Earth's Si → ~10⁴⁷ transistors → finite compute ceiling |
| Information vs Data | Info requires a subject; data is a physical encoding |
| ASCII | 1 byte, 256 chars |
| Unicode / UTF-8 | ~155,000 code points, variable-width 1–4 bytes |
| int8 signed | −128 to +127; binary MSB=1 means negative |
| IEEE 754 float32 | 1 sign + 8 exponent + 23 mantissa, range ≈ ±10³⁸ |
| Qubit | n qubits = all 2ⁿ states simultaneously |
| Data growth | Unstructured data exploded post-2000; outpaces compute growth |
| Googol | 10¹⁰⁰ — bigger than atoms in universe |
| Graham's number | g63 using arrow-notation; largest used in a math proof |
| TREE(3) | Incomprehensibly larger than Graham's number |
