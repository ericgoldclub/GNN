# Generative Neural Networks – Exercises

Homework for the lecture "Generative neural networks for the sciences" (WS 2026/27). Each `Abgabe N/` folder is one exercise sheet.

## Workflow

**Roadmap feature**:
One bullet of a phase in `ROADMAP.md`; a long-term goal, not a task.
_Avoid_: roadmap task, roadmap item

**Spec**:
A GitHub issue that describes one roadmap feature in full, written after a grilling session.

**Ticket**:
A GitHub issue cut from a spec; the unit of work of one implementation session.
_Avoid_: task

**Map**:
The `/wayfinder` issue that plans one roadmap phase; its decision tickets hold the open design questions.
_Avoid_: plan, phase issue

**Grilling session**:
A question-and-answer design discussion, held inside a decision ticket of a map.

**Measured / derived / guess**:
The origin of every number stated: read off a run or test, worked out from known quantities, or estimated.

**Within tolerance**:
Two results whose difference stays below a stated tolerance, with the tolerance's origin (measured or derived) named.
_Avoid_: same results, agrees, matches (without the tolerance)

## Language

### Hyperparameter study

**Base configuration**:
The fixed set of training and architecture hyperparameters from which each one-at-a-time sweep varies a single value.
_Avoid_: Default config, standard setting

**Sweep**:
A series of training runs in which exactly one hyperparameter of the base configuration is varied.
_Avoid_: Grid search, scan

**Selection score**:
The single number a hyperparameter study ranks configurations by, lower being better: test MSE for the autoencoders (Exercise 2), test NLL for the invertible networks (Exercise 3).
_Avoid_: Metric, objective

**Combined configuration**:
The configuration made by taking, for every hyperparameter, the value that gave the best selection score in that hyperparameter's sweep.
_Avoid_: Merged config, optimal config

**Best configuration**:
Whichever configuration, among all sweep runs and the combined configuration, has the best selection score.
_Avoid_: Optimal configuration, final model

**Weak configuration**:
The sweep run with the worst selection score, shown as a visual contrast to the best configuration.
_Avoid_: Worst model, bad config

### Autoencoder

**Code**:
The output of the encoder for one data point. In an autoencoder its dimension is the bottleneck size; in an invertible network it equals the data dimension.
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

### Invertible network

**Important code dimensions**:
The first k code dimensions of an invertible network trained with an artificial bottleneck; reconstruction must succeed from these alone.
_Avoid_: Latent bottleneck, main dims

**Detail code dimensions**:
The code dimensions beyond the first k, which carry what reconstruction does not need.
_Avoid_: Unimportant dims, nuisance dims, residual code
