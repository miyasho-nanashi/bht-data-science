# Advanced Software Engineering — Week 2
**Reinforcement Learning & Q-Learning**  
Dr. Harald Stein / Prof. Dr. Selcan Ipek-Ugay | BHT Berlin | Oct 13, 2026

> **In-class coverage:** Slides 1–22 (approx.) — What is RL through Temporal Difference intro  
> **Supplementary (from slides 23–45):** Full Q-Learning, Q-Table, Taxi use case

---

## Key Concepts This Week

- The 3 types of ML and where RL fits
- The agent–environment loop: how an agent learns by doing
- MDP (Markov Decision Process): the formal framework for RL
- Rewards, discounting, and why we care about the future
- State vs observation, discrete vs continuous action spaces
- Exploration vs exploitation dilemma
- Policy π and what "optimal policy" means
- Bellman Equation — the core RL math
- Temporal Difference (TD) Learning
- Q-Learning and Q-tables (off-policy)
- SARSA vs Q-Learning (on-policy vs off-policy)

---

## 1. The 3 Types of Machine Learning

| Type | How it learns | Labels needed? | Example |
|------|--------------|----------------|---------|
| **Supervised** | From labeled examples | Yes | Fraud classifier with known fraud/legit labels |
| **Unsupervised** | From patterns in data, no labels | No | Clustering sellers by behavior (risk tiering) |
| **Reinforcement** | From trial-and-error + rewards | No (learns from environment) | Agent learns to route fraud cases optimally |

**RL is different:** the agent is not given right answers — it discovers them by trying actions and seeing what reward (or penalty) comes back.

---

## 2. The Agent–Environment Loop

This is the core idea of RL:

```
     ┌─────────────────────────────────┐
     │           ENVIRONMENT           │
     │  (the world the agent lives in) │
     └────────────┬──────────┬─────────┘
                  │ State St │ Reward Rt
                  ▼          ▼
             ┌──────────────────┐
             │      AGENT       │
             │ (takes actions)  │
             └────────┬─────────┘
                      │ Action At
                      ▼
            back to Environment
```

**Each step:**
1. Agent observes current **state** `S_t`
2. Agent chooses an **action** `A_t`
3. Environment gives back a **reward** `R_{t+1}` and new **state** `S_{t+1}`
4. Repeat

**eBay analogy:** Think of your risk scoring system. The "agent" is the decision engine. The "state" is the seller's current features (underpricing ratio, account age, item count). The "action" is: approve / flag / ban. The "reward" is: +10 if action was correct, -10 if you missed a fraudster.

---

## 3. MDP — Markov Decision Process

RL problems are formally defined as an MDP — a 5-tuple:

```
MDP = (S, A, T, R, γ)
```

| Symbol | Meaning | Example |
|--------|---------|---------|
| **S** | Set of all possible states | All possible seller risk profiles |
| **A** | Set of all possible actions | {approve, flag, ban} |
| **T** | Transition function `T(s, a, s')` — probability of reaching s' from s via action a | P(seller banned → new account created) |
| **R** | Reward function `R(s, a)` — reward for taking action a in state s | +10 for catching fraud, -1 for false positive |
| **γ** | Discount factor (0 < γ < 1) | 0.99 — future rewards matter almost as much as immediate ones |

### The Markov Property

> **"Only the current state matters. History is irrelevant."**

`P(S_{t+1} | S_t) = P(S_{t+1} | S_1, S_2, ..., S_t)`

In practice: your full account history is compressed into features (state). The model only sees the current state vector — not every raw event.

---

## 4. Rewards & Discounting

The agent's goal is to **maximize total future reward**, not just immediate reward.

### Cumulative Return

```
R(τ) = r_{t+1} + r_{t+2} + r_{t+3} + ...
     = Σ_{k=0}^{∞} γᵏ · r_{t+k+1}
```

### Why discount? (γ < 1)

- A reward now is worth more than the same reward later
- Prevents infinite sums in ongoing tasks
- γ = 0.99 → future rewards decay slowly (long-term thinking)
- γ = 0.5 → future rewards decay fast (short-term thinking)
- Typical range: **γ = 0.95 to 0.99**

**Example:** Catching a fraud ring now (+100) vs discovering it over 6 months (+100 discounted by γ⁶ ≈ 73 at γ=0.95) — acting now is still worth more.

---

## 5. State Space vs Observation

| | **State (S)** | **Observation (O)** |
|---|---|---|
| Information | Complete — full internal state of environment | Partial — only what the agent can "see" |
| Example | Every card in a poker game | Only your own hand |
| eBay example | Complete seller history, all linked accounts, device fingerprints | Only the signals your model receives |

In practice, agents usually work with **observations**, not full state. When observation = state, the problem is "fully observable."

---

## 6. Action Space

| Type | Description | Example |
|------|-------------|---------|
| **Discrete** | Finite set of choices | {up, down, left, right} or {approve, flag, ban} |
| **Continuous** | Infinite range of values | Set fraud threshold to any value in [0.0, 1.0] |

Discrete action spaces → Q-tables work well.  
Continuous action spaces → need neural networks (Deep RL / policy gradient methods).

---

## 7. Task Types

| Type | Definition | Example |
|------|-----------|---------|
| **Episodic** | Has a clear end (terminal state) | Chess game ends at checkmate; fraud case resolves |
| **Continuous** | Never ends, ongoing | Fraud monitoring system running 24/7 |

For episodic tasks: the agent resets after each episode and tries to improve over time.

---

## 8. Exploration vs Exploitation

This is one of the core dilemmas in RL:

- **Exploitation:** Use what you already know works (take the best known action)
- **Exploration:** Try something new — maybe find something better

**The problem:** If you always exploit, you get stuck in local optima. If you always explore, you never use what you learned.

### ε-greedy Strategy

```
With probability ε:   take a RANDOM action  (explore)
With probability 1-ε: take the BEST known action  (exploit)
```

Typically ε starts high (explore more early on) and decays over training.

**eBay analogy:** Your fraud model always flags the same pattern (exploit). But occasionally, randomly checking unusual accounts (explore) might reveal new fraud ring patterns you hadn't seen.

---

## 9. Policy π — What the Agent Does

A **policy** maps states to actions. It's the agent's "strategy."

```
π(s) → a       (deterministic: always does the same action in state s)
π(a|s)         (stochastic: probability distribution over actions given state s)
```

**Goal:** Find the **optimal policy π*** that maximizes expected cumulative reward.

### Value Function V_π(s)

How good is it to be in state `s` under policy `π`?

```
V_π(s) = E_π[R(τ) | S_t = s]
```

Expected total return starting from state `s`, following policy `π`.

---

## 10. Bellman Equation

The Bellman Equation is the key formula in RL. It says:

> **"The value of a state = immediate reward + discounted value of the next state"**

```
V_π(s) = E_π[ R_{t+1} + γ · V_π(S_{t+1}) | S_t = s ]
```

This is recursive — you express the value of NOW in terms of the value of the FUTURE.

**Intuition:** Your current seller risk score should reflect today's signals PLUS the discounted expected future risk of this seller.

---

## 11. Temporal Difference (TD) Learning

**Problem:** We can't compute V_π(s) exactly (we don't know the transition probabilities T).  
**Solution:** Learn it from experience, updating after each step.

### TD(0) Update Rule

```
V(S_t) ← V(S_t) + α [ R_{t+1} + γ·V(S_{t+1}) - V(S_t) ]
```

| Term | Meaning |
|------|---------|
| `V(S_t)` | Current estimate of value at state S_t |
| `α` | Learning rate (how much we update per step) |
| `R_{t+1}` | Reward we just got |
| `γ·V(S_{t+1})` | Discounted estimate of next state's value |
| `R_{t+1} + γ·V(S_{t+1}) - V(S_t)` | **TD error** — how wrong our current estimate was |

**Key insight:** We use the next state's estimated value as a target — no need to wait until the episode ends.

### TD vs Monte Carlo vs Dynamic Programming

| Method | When it updates | Needs full model? |
|--------|----------------|-------------------|
| Dynamic Programming | Requires knowing T and R exactly | Yes |
| Monte Carlo | Only at end of episode | No |
| **TD Learning** | After every step | No ← best for online learning |

---

## 12. Q-Learning *(supplementary — slides 27+)*

### Q-Function (Action-Value Function)

Instead of valuing states, we value **state-action pairs**:

```
Q(s, a) = expected total reward from state s, taking action a, then following optimal policy
```

**Relationship:**
```
V*(s) = max_a Q*(s, a)
π*(s) = argmax_a Q*(s, a)
```

Once you know Q, the optimal action is always the one with the highest Q-value.

### Q-Learning Update Rule

```
Q(s, a) ← Q(s, a) + α [ R(s,a) + γ · max_a' Q(s', a') - Q(s, a) ]
```

**Off-policy:** learns the optimal Q-function regardless of which policy is actually used during training.

### Q-Table

For discrete state and action spaces, store Q-values in a table:

```
         | Action 0 | Action 1 | Action 2 | ...
State 0  |   Q(0,0) |   Q(0,1) |   Q(0,2) |
State 1  |   Q(1,0) |   Q(1,1) |   Q(1,2) |
State 2  |   Q(2,0) |   Q(2,1) |   Q(2,2) |
...      |          |          |          |
```

### Q-Table Training Loop

```
1. Initialize Q-table with zeros (or random values)
2. For each episode:
   a. Reset environment → get initial state S
   b. For each step:
      i.   Choose action A using ε-greedy (explore or exploit)
      ii.  Perform action A → get reward R and next state S'
      iii. Update: Q(S,A) ← Q(S,A) + α[R + γ·max_a'Q(S',a') - Q(S,A)]
      iv.  S ← S'
   c. Until terminal state or step limit reached
```

### SARSA vs Q-Learning

| | **SARSA** (on-policy) | **Q-Learning** (off-policy) |
|---|---|---|
| Update uses | Next action actually taken | Best possible next action |
| Formula | Q(S,A) + α[R + γ·Q(S',A') - Q(S,A)] | Q(S,A) + α[R + γ·max Q(S',a') - Q(S,A)] |
| Behavior | Safer, avoids risky paths | Finds optimal but may be riskier |
| Cliff walking | Takes longer safe path | Takes shortest path near cliff |

### Cliff Walking Example

Grid world with a cliff. Falling off = -100 reward.

- **SARSA:** Learns to take the safe route away from the cliff (because it actually uses ε-greedy actions which might cause falls)
- **Q-Learning:** Learns the shortest optimal path right along the cliff edge (because it assumes optimal future behavior)

### Taxi Driver Use Case

```
Grid: 5×5 = 25 cells
Passenger pickup: 4 possible locations (R, G, Y, B)
Destination: 4 possible locations
States: 25 × 5 × 4 = 500 states  (25 positions × 5 passenger positions × 4 destinations)
Actions: 6 (N, S, E, W, pickup, dropoff)
Rewards:
  - Each move: -1
  - Wrong pickup/dropoff: -10
  - Successful delivery: +20
```

Agent starts with random Q-table, learns via Q-learning over many episodes.

---

## Key Formulas Summary

| Formula | What it is |
|---------|------------|
| `R(τ) = Σ γᵏ r_{t+k+1}` | Discounted cumulative return |
| `V_π(s) = E_π[R_{t+1} + γ·V_π(S_{t+1})]` | Bellman equation for state value |
| `V(S_t) ← V(S_t) + α[R_{t+1} + γV(S_{t+1}) - V(S_t)]` | TD(0) update |
| `Q(s,a) ← Q(s,a) + α[R + γ·max_a' Q(s',a') - Q(s,a)]` | Q-Learning update |
| `π*(s) = argmax_a Q*(s,a)` | Optimal policy from Q-function |
