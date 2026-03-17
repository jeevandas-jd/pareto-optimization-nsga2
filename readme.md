# 🔥 ParetoForge-NSGA2

### Multi-Objective Optimization using NSGA-II (Non-dominated Sorting Genetic Algorithm II)

---

## 🚀 Overview

**ParetoForge-NSGA2** is a Python-based implementation of the **NSGA-II algorithm**, one of the most widely used evolutionary algorithms for solving **multi-objective optimization problems (MOOPs)**.

Unlike traditional optimization techniques that aim for a single optimal solution, this project finds a **set of optimal trade-off solutions**, known as the **Pareto Front**.

---

## 🎯 What is Multi-Objective Optimization?

In real-world problems, we often need to optimize multiple conflicting objectives simultaneously.

### Example:

* Minimize cost 💰
* Maximize performance ⚡

Improving one often degrades the other → leading to **trade-offs**.

---

## ⭐ What is NSGA-II?

NSGA-II (Non-dominated Sorting Genetic Algorithm II) is an advanced evolutionary algorithm that:

* Performs **fast non-dominated sorting**
* Maintains **solution diversity using crowding distance**
* Uses **elitism to preserve best solutions**
* Efficiently approximates the **Pareto Front**

---

## 🧠 Key Concepts

### 1. Pareto Dominance

A solution A dominates B if:

* A is better or equal in all objectives
* A is strictly better in at least one

---

### 2. Pareto Front

A set of **non-dominated solutions** representing optimal trade-offs.

---

### 3. Non-Dominated Sorting

Population is divided into layers:

* Front 1 → Best solutions
* Front 2 → Dominated by Front 1
* ...

---

### 4. Crowding Distance

Ensures diversity by favoring solutions in **less crowded regions**.

---

### 5. Elitism

Best solutions are preserved across generations.

---

## ⚙️ Algorithm Workflow

1. Initialize random population
2. Evaluate objective functions
3. Generate offspring via crossover + mutation
4. Combine parent and offspring populations
5. Perform non-dominated sorting
6. Select next generation using:

   * Pareto rank
   * Crowding distance
7. Repeat until convergence

---

## 💻 Project Structure

```
ParetoForge-NSGA2/
│
├── nsga2.py              # Core NSGA-II implementation
├── objectives.py        # Objective functions
├── utils.py             # Sorting, crowding distance, helpers
├── visualize.py         # Pareto front plotting
├── requirements.txt
└── README.md
```

---

## 🧪 Example Problem

This project demonstrates NSGA-II using two conflicting objectives:

```
f1(x) = x²
f2(x) = (x - 2)²
```

Goal:

* Minimize both functions simultaneously

---

## 📊 Output

The algorithm produces a **Pareto Front**:

* Each point represents a trade-off solution
* No solution is strictly better than another

---

## 📈 Visualization

The Pareto Front can be visualized using matplotlib:

* X-axis → Objective 1
* Y-axis → Objective 2

---

## 🛠️ Installation

```bash
git clone https://github.com/your-username/ParetoForge-NSGA2.git
cd ParetoForge-NSGA2

pip install -r requirements.txt
```

---

## ▶️ Usage

```bash
python nsga2.py
```

---

## 🔥 Applications

This implementation can be extended to:

### 🌱 Agriculture

* Maximize crop yield
* Minimize water usage

### 🤖 Machine Learning

* Maximize accuracy
* Minimize model size

### 🏥 Healthcare

* Maximize prediction accuracy
* Minimize response time

### ⚡ Engineering Design

* Strength vs weight optimization

---


## 📚 References

* Kalyanmoy Deb et al., "A Fast and Elitist Multiobjective Genetic Algorithm: NSGA-II"
* Evolutionary Computation Journal (2002)

---


---

## 📜 License

MIT License

---

## 💡 Author

**Jeevandas M S**


---


