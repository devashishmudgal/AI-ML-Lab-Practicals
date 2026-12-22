# Practical 20: Bayesian Network

# Given probabilities
P_B = 0.001
P_E = 0.002

# Probability of alarm
P_A_BE = 0.95
P_A_BnE = 0.94
P_A_nBE = 0.29
P_A_nBnE = 0.001

# Joint probability of Burglary, Earthquake and Alarm
P_joint = P_B * P_E * P_A_BE

print("Joint Probability:", P_joint)

# Total probability of Alarm
P_A = (
    P_B * P_E * P_A_BE +
    P_B * (1-P_E) * P_A_BnE +
    (1-P_B) * P_E * P_A_nBE +
    (1-P_B) * (1-P_E) * P_A_nBnE
)

# Probability of Burglary given Alarm
P_B_A = (P_B * (
    P_E * P_A_BE +
    (1-P_E) * P_A_BnE
)) / P_A

print("Probability of Alarm:", P_A)
print("Probability of Burglary given Alarm:", P_B_A)