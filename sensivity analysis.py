import numpy as np
import matplotlib.pyplot as plt
from scipy.stats import norm

# Define the model
def profit(price, cost, quantity):
    return (price - cost) * quantity

# Model parameters and their probability distributions
price_mean = 100  # Mean price
price_std = 10    # Standard deviation of price
cost_mean = 50    # Mean cost
cost_std = 5      # Standard deviation of cost
quantity = 1000   # Fixed quantity of products

# Number of simulations
num_simulations = 10000

# Sample from the price and cost distributions using norm
prices = norm.rvs(loc=price_mean, scale=price_std, size=num_simulations)  # Normal distribution for price
costs = norm.rvs(loc=cost_mean, scale=cost_std, size=num_simulations)    # Normal distribution for cost

# Calculate profit for each simulation
profits = profit(prices, costs, quantity)

# Sensitivity analysis: evaluate the impact of price and cost changes
sensitivity_price = np.corrcoef(prices, profits)[0, 1]
sensitivity_cost = np.corrcoef(costs, profits)[0, 1]

print(f"Sensitivity to Price: {sensitivity_price}")
print(f"Sensitivity to Cost: {sensitivity_cost}")

# Plot the results
plt.figure(figsize=(10, 6))

# Profit distribution
plt.subplot(2, 1, 1)
plt.hist(profits, bins=50, color='skyblue', edgecolor='black')
plt.title('Distribution of Profit')
plt.xlabel('Profit')
plt.ylabel('Frequency')

# Sensitivity to price
plt.subplot(2, 1, 2)
plt.scatter(prices, profits, alpha=0.2, color='r')
plt.title('Sensitivity to Price')
plt.xlabel('Price')
plt.ylabel('Profit')

plt.tight_layout()
plt.show()
