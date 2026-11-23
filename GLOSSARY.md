# Generative Neural Networks – Exercises

Homework for the lecture "Generative neural networks for the sciences" (WS 2026/27). Each `Abgabe N/` folder is one exercise sheet.

## Language

### Hyperparameter study

**Base configuration**:
The fixed set of training and architecture hyperparameters from which each one-at-a-time sweep varies a single value.
_Avoid_: Default config, standard setting

**Sweep**:
A series of training runs in which exactly one hyperparameter of the base configuration is varied.
_Avoid_: Grid search, scan

**Combined configuration**:
The configuration made by taking, for every hyperparameter, the value that gave the lowest test MSE in that hyperparameter's sweep.
_Avoid_: Merged config, optimal config

**Best configuration**:
Whichever configuration, among all sweep runs and the combined configuration, has the lowest test MSE.
_Avoid_: Optimal configuration, final model

**Weak configuration**:
The sweep run with the highest test MSE, shown as a visual contrast to the best configuration.
_Avoid_: Worst model, bad config

### Autoencoder

**Code**:
The output of the encoder for one data point; its dimension is the bottleneck size.
_Avoid_: Latent, embedding, representation

**Code distribution**:
The distribution of codes obtained by encoding a dataset (the push-forward through the encoder).
_Avoid_: Latent space, latent distribution

**Synthetic data**:
Data points produced by sampling codes from a model of the code distribution (a GMM, or the standard normal in Task 2) and passing them through the decoder.
_Avoid_: Generated samples, fake data

**MMD weight**:
The factor multiplying the MMD term in the training loss of the MMD autoencoder; the reconstruction term has weight 1.
_Avoid_: Lambda, beta, regularization strength

**Noise level**:
The `noise` argument of `make_moons`, i.e. the standard deviation of the Gaussian noise added to the two-moons points.
_Avoid_: Noise, sigma
