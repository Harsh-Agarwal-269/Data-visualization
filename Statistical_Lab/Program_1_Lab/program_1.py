# ============================================================
# Program 1: Probability Computation, Conditional Probability & Bayes' Theorem
# ============================================================
import numpy as np
import matplotlib.pyplot as plt
import itertools

np.random.seed(42)

# ============================================================
# PART 1A: CLASSICAL PROBABILITY (Coin Toss)
# ============================================================
print("=" * 60)
print("PART 1A: CLASSICAL PROBABILITY")
print("=" * 60)

coin_space = ['H', 'T']
two_coin = list(itertools.product(coin_space, coin_space))
print('Sample Space:', two_coin)

two_heads = [s for s in two_coin if s.count('H') == 2]
P_2H = len(two_heads) / len(two_coin)
print(f'P(2 Heads) = {P_2H}')

# ============================================================
# PART 1A (Cont.): DICE - ADDITION RULE
# ============================================================
print("\n" + "=" * 60)
print("PART 1A: DICE - ADDITION RULE")
print("=" * 60)

dice = list(range(1, 7))
A = [x for x in dice if x % 2 == 0]   # Even
B = [x for x in dice if x > 3]        # Greater than 3
P_A = len(A) / 6
P_B = len(B) / 6
P_AB = len(set(A) & set(B)) / 6
print(f'P(A∪B) = P(A)+P(B)-P(A∩B) = {P_A + P_B - P_AB:.4f}')

# ============================================================
# PART 1B: EMPIRICAL PROBABILITY & CONVERGENCE
# ============================================================
print("\n" + "=" * 60)
print("PART 1B: EMPIRICAL CONVERGENCE")
print("=" * 60)

for n in [10, 100, 1000, 10000]:
    tosses = np.random.binomial(1, 0.5, n)
    print(f'n={n:>6}: P(H)={tosses.mean():.4f}')

# ============================================================
# PART 1C: BAYES' THEOREM (Medical Diagnostic Test)
# ============================================================
print("\n" + "=" * 60)
print("PART 1C: BAYES' THEOREM")
print("=" * 60)

P_Disease = 0.01    # Prior: 1% of the population has the disease
P_Pos_D   = 0.99    # Sensitivity: P(Positive | Disease)
P_Pos_ND  = 0.05    # False Positive Rate: P(Positive | No Disease)

# Total Probability
P_Pos = P_Pos_D * P_Disease + P_Pos_ND * (1 - P_Disease)
# Bayes' Theorem
P_D_Pos = (P_Pos_D * P_Disease) / P_Pos
print(f'P(Disease | Positive) = {P_D_Pos:.4f} ({P_D_Pos * 100:.2f}%)')

# ============================================================
# PART 2: VISUALIZATION (Law of Large Numbers)
# ============================================================
n_total = 10000
tosses = np.random.binomial(1, 0.5, n_total)
emp_prob = np.cumsum(tosses) / np.arange(1, n_total + 1)

plt.figure(figsize=(10, 4))
plt.plot(emp_prob, color='steelblue', linewidth=1)
plt.axhline(0.5, color='red', linestyle='--', label='True P=0.5')
plt.xscale('log')
plt.title('Empirical Probability Convergence (Law of Large Numbers)')
plt.xlabel('Number of Trials (log scale)')
plt.ylabel('Empirical Probability')
plt.legend()
plt.tight_layout()
plt.savefig('plots/P1_empirical_convergence.png', dpi=150, bbox_inches='tight')
plt.show()

print("\nProgram 1 Completed Successfully.")
