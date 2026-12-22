
# Practical 19: Bayes' Theorem

# Given probabilities
P_D = 0.01       # Probability of disease
P_notD = 0.99    # Probability of no disease
P_Pos_D = 0.90   # Positive test if disease exists
P_Pos_notD = 0.05  # False positive rate

# Total probability of positive test
P_Pos = (P_Pos_D * P_D) + (P_Pos_notD * P_notD)

# Bayes' theorem
P_D_Pos = (P_Pos_D * P_D) / P_Pos

print("Probability of positive test:", P_Pos)
print("Posterior probability of disease:", P_D_Pos)
print("Percentage:", P_D_Pos * 100, "%")
