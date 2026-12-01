import torch

# Probabilities assigned to correct tokens
probabilities = torch.tensor([0.5, 0.8, 0.9])

# Sequence probability
sequence_probability = probabilities.prod()

# Log Likelihood
log_likelihood = torch.log(probabilities).sum()

# Negative log likelihood
loss = -log_likelihood

print("Sequence probability:", sequence_probability.item())
print("Log likelihood:", log_likelihood.item())
print("Loss:", loss.item())