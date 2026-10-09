# Advanced Software Engineering — Week 1 Lecture Notes
**Course:** Advanced Software Engineering (M02)
**Instructors:** Prof. Dr. Selcan Ipek-Ugay, Dr. Harald Stein
**Institution:** BHT Berlin, WiSe 2026/27
**Schedule:** Tuesdays 8:30–10:00, Room B444
**GitHub:** https://github.com/TreeDucate/BHT_advanced_software_engineering_WiSe202627

---

## Course Structure

**Part I (Dr. Stein, weeks 1–8):** ML theory
- Reinforcement Learning (weeks 1–2)
- NLP & LLMs (weeks 3–5)
- MLOps (week 6)
- Data Mesh / Decentralized Data Governance (week 7)

**Part II (Prof. Ipek-Ugay, weeks 9–16):** Professional software development
- Transform ML prototype → production software
- Architecture, testing, documentation

### Assessment
- **4 Moodle tests (on-site, mandatory):** 70% — average 4.0+ required
- **Project presentation + submission:** 30%
- No final exam — one continuous project throughout the semester

### Grading Scale
| % | 95 | 90 | 85 | 80 | 75 | 70 | 65 | 60 | 55 | 50 | <50 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Grade | 1.0 | 1.3 | 1.7 | 2.0 | 2.3 | 2.7 | 3.0 | 3.3 | 3.7 | 4.0 | 5.0 |

### Project
- Team of **3 students**
- Part I: Build a **working ML prototype**
- Part II: Transform into **professional application** (same team, same codebase)
- Submissions via **public Git repo**
- Language: **Python** (VSCode / PyCharm / Spyder)

---

## Lecture 1: Reinforcement Learning & Q-Learning

### What is Reinforcement Learning?
- Type of ML where an **agent** learns to behave in an **environment**
- Agent takes actions → impacts environment → reaches new states → receives reward/penalty
- Goal: **maximize cumulative reward** over time
- Agent develops a **policy** — a guideline on which action to take in a given state

### RL vs Supervised vs Unsupervised

| | Supervised | Unsupervised | Reinforcement |
|---|---|---|---|
| Input | Labeled data | Unlabeled data | Collected via trial & error |
| Task | Classification, regression | Clustering, patterns | Reward-based exploration |
| Output | Maps input → output | Finds similarities | Maximizes cumulative reward |

### Applications
- Game playing, Grid world navigation
- Multi-armed bandit problems (A/B testing, advertising)
- Dynamic pricing, Customer service automation

---

## Core RL Concepts

### Markov Decision Process (MDP)
- Mathematical framework for decision-making with partial randomness
- **Markov Property:** agent only needs current state to decide — no history needed

### Key Components
- **State (S):** complete description of the world (e.g. board game positions)
- **Observation:** partial description (e.g. video game screenshot, trading data)
- **Action Space:** set of all possible actions
  - Discrete: finite actions (board game moves)
  - Continuous: infinite actions (steering angle)
- **Reward:** feedback signal after each action — the only feedback for the agent
- **Policy π(a|s):** probability of taking action `a` in state `s` — the agent's "brain"
  - Deterministic: always same action for a state
  - Stochastic: probability distribution over actions

### Reward & Discounting
- **Discount rate γ** (gamma) between 0 and 1 (typically 0.95–0.99)
- Higher γ = agent cares more about long-term reward
- Future rewards discounted by γ^t (time step)

### Tasks
- **Episodic:** has start + end (terminal state) — e.g. game
- **Continuous:** no terminal state — agent interacts forever

### Exploration vs Exploitation
- **Exploration:** try new actions to discover outcomes
- **Exploitation:** use known good actions to maximise reward
- **ε-greedy strategy:** with probability ε take random action, otherwise take best known action

---

## Theoretical Foundations

### Policy
- Finding optimal policy π* by iterating between **policy evaluation** and **policy improvement**
- Converges to optimal policy π* and optimal value function V*

### Bellman Equation
- Instead of calculating value as sum of all future rewards (expensive):
- Value = immediate reward + discounted value of next state
- Foundation of all RL value-based methods

### Temporal Difference (TD) Learning
- Updates value estimates **after each step** (not at end of episode)
- Advantages over alternatives:
  - vs Exhaustive search: no need to evaluate all paths
  - vs Dynamic Programming: doesn't require complete environment model
  - vs Monte Carlo: updates every step, not just at episode end

---

## Q-Learning

### What is it?
- **Off-policy**, value-based method using TD approach
- Trains an **action-value function Q(s,a)**
- Q(s,a) = expected return of taking action `a` in state `s`

### On-policy vs Off-policy
| | On-policy (SARSA) | Off-policy (Q-Learning) |
|---|---|---|
| Updates | Same policy used for acting + updating | Different policy for acting vs updating |
| Behaviour | "Play best move from existing policy" | "Play best short-term move, update if better" |
| Stability | More stable | Less stable |
| Exploration | Less explorative | More explorative |

### Q-Table
- Table where rows = states, columns = actions, entries = Q-values
- Agent picks action with highest Q-value in current state
- Updated iteratively via ε-greedy: mostly exploit, occasionally explore randomly

### Q-Table Training Loop
1. Initialize Q-table (all zeros)
2. Select action using ε-greedy (exploit Q-table or random)
3. Perform action in environment
4. Measure reward
5. Update Q(s,a) using Bellman equation
6. Repeat until convergence

### Q-Learning Update Formula
```
Q(s,a) ← Q(s,a) + α · [R + γ · max_a'(Q(s',a')) - Q(s,a)]
```
where α = learning rate, γ = discount factor, R = reward received

---

## Tutorial Use Case: Taxi Driver
- **Task:** taxi picks up passengers and drops them at destination on a 5×5 grid
- **State space:** 25 grid positions × 5 pickup locations × 4 destinations = **500 states**
- **Action space:** Down, Up, Left, Right, Pick up, Drop off (6 actions)
- **Rewards:** Move = -1, Failed drop-off = -10, Successful drop-off = +10
- Goal: train Q-table so taxi learns optimal pickup/dropoff strategy

---

## Key References
- Sutton & Barto: *Reinforcement Learning: An Introduction* — http://incompleteideas.net/book/bookdraft2017nov5.pdf
- TD Learning: https://towardsdatascience.com/introduction-to-reinforcement-learning-rl-part-6-temporal-difference-td-learning-2a12f0aba9f9
- Taxi tutorial: https://towardsdatascience.com/solving-the-taxi-environment-with-q-learning-a-tutorial-c76c22fc5d8f
