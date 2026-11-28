"""PROTOTYPE (throwaway) for wayfinder ticket "P1: MMD² evaluation fit for flows".

Question: is the ex02 MMD² (biased V-statistic, IMQ kernel, fixed bandwidths
doubling_bandwidths(5) = 0.25..4) a sound yardstick for two moons, the hexagon GMM
and 64-d digits? Compared against: the unbiased U-statistic, and bandwidths scaled
by the median pairwise distance of the reference data.

For each dataset: a reference "test set" vs. candidate samples that are
  - true      : fresh samples from the true distribution (the floor; ideally 0)
  - slightly / clearly corrupted versions.
Each comparison is repeated over seeds, giving mean ± std. A good yardstick ranks
the candidates correctly, and "slight" corruption sits several stds above "true".

Run:  python prototype_mmd_check.py
"""
import time

import numpy as np
from scipy.spatial.distance import cdist
from sklearn.datasets import load_digits, make_moons

REPEATS = 10
N = 1000  # points per sample (test set and candidate)


# ---------- MMD variants ----------
def doubling_bandwidths(count, smallest=None):
    if smallest is None:
        smallest = 2.0 ** (-(count - 1) / 2)
    return [smallest * 2.0**k for k in range(count)]


def imq_kernels(x, y, bandwidths):
    xy = np.concatenate([x, y])
    sq = cdist(xy, xy, "sqeuclidean")
    return sum(h**2 / (h**2 + sq) for h in bandwidths), len(x)


def mmd2_biased(x, y, bw):  # ex02 version (V-statistic)
    k, n = imq_kernels(x, y, bw)
    return k[:n, :n].mean() + k[n:, n:].mean() - 2 * k[:n, n:].mean()


def mmd2_unbiased(x, y, bw):  # U-statistic: drop the diagonal of the within-sample terms
    k, n = imq_kernels(x, y, bw)
    m = len(y)
    kxx, kyy = k[:n, :n], k[n:, n:]
    return ((kxx.sum() - np.trace(kxx)) / (n * (n - 1))
            + (kyy.sum() - np.trace(kyy)) / (m * (m - 1))
            - 2 * k[:n, n:].mean())


def median_scale(x, rng):
    sub = x[rng.choice(len(x), min(len(x), 1000), replace=False)]
    return np.median(cdist(sub, sub)[np.triu_indices(len(sub), 1)])


# ---------- datasets and corruptions ----------
def moons(n, rng, noise=0.1, shift=0.0, drop_one=False):
    x, y = make_moons(2 * n if drop_one else n, noise=noise, random_state=rng.integers(1 << 30))
    if drop_one:
        return x[y == 0][:n]
    x[y == 1] += [0, shift]
    return x


def gaussian_fit(ref, n, rng):
    return rng.multivariate_normal(ref.mean(0), np.cov(ref.T), n)


def hexagon(n, rng, sigma=0.1, drop=None, weights=None):
    angles = np.arange(6) * np.pi / 3
    centers = np.stack([np.cos(angles), np.sin(angles)], 1)
    w = np.ones(6) if weights is None else np.asarray(weights, float)
    if drop is not None:
        w[drop] = 0
    comp = rng.choice(6, n, p=w / w.sum())
    return centers[comp] + sigma * rng.standard_normal((n, 2))


DIGITS = load_digits().data / 16.0  # 1797 x 64, scaled to [0, 1]


def digits_split(rng):
    idx = rng.permutation(len(DIGITS))
    return DIGITS[idx[:898]], DIGITS[idx[898:]]


def build_cases():
    # each case: name -> (reference_fn(rng), {candidate_name: candidate_fn(rng, ref)})
    return {
        "two moons (noise 0.1)": (
            lambda r: moons(N, r),
            {
                "true": lambda r, ref: moons(N, r),
                "noise 0.13": lambda r, ref: moons(N, r, noise=0.13),
                "noise 0.2": lambda r, ref: moons(N, r, noise=0.2),
                "lower moon +0.1": lambda r, ref: moons(N, r, shift=0.1),
                "one moon only": lambda r, ref: moons(N, r, drop_one=True),
                "gaussian fit": lambda r, ref: gaussian_fit(ref, N, r),
            },
        ),
        "hexagon GMM (sigma 0.1)": (
            lambda r: hexagon(N, r),
            {
                "true": lambda r, ref: hexagon(N, r),
                "sigma 0.13": lambda r, ref: hexagon(N, r, sigma=0.13),
                "one peak half weight": lambda r, ref: hexagon(N, r, weights=[0.5, 1, 1, 1, 1, 1]),
                "one peak missing": lambda r, ref: hexagon(N, r, drop=0),
                "sigma 0.25": lambda r, ref: hexagon(N, r, sigma=0.25),
                "gaussian fit": lambda r, ref: gaussian_fit(ref, N, r),
            },
        ),
    }


def run_2d():
    fixed = doubling_bandwidths(5)
    for title, (ref_fn, cands) in build_cases().items():
        scale = median_scale(ref_fn(np.random.default_rng(0)), np.random.default_rng(0))
        scaled = [scale * m for m in doubling_bandwidths(5)]
        print(f"\n=== {title}   n={N}, {REPEATS} repeats, median pairwise dist={scale:.2f}")
        print(f"{'candidate':<22}{'biased/fixed (ex02)':>22}{'unbiased/fixed':>22}{'unbiased/median':>22}")
        for cname, cfn in cands.items():
            vals = {k: [] for k in ("bf", "uf", "um")}
            for s in range(REPEATS):
                r = np.random.default_rng(1000 + s)
                ref = ref_fn(r)
                c = cfn(r, ref)
                vals["bf"].append(mmd2_biased(ref, c, fixed))
                vals["uf"].append(mmd2_unbiased(ref, c, fixed))
                vals["um"].append(mmd2_unbiased(ref, c, scaled))
            cells = "".join(f"{np.mean(v):>13.5f} ±{np.std(v):.5f}" for v in vals.values())
            print(f"{cname:<22}{cells}")


def run_digits():
    fixed = doubling_bandwidths(5)
    scale = median_scale(DIGITS, np.random.default_rng(0))
    scaled = [scale * m for m in doubling_bandwidths(5)]
    rng0 = np.random.default_rng(0)
    cands = {
        "true (other half)": lambda r, ref, other: other,
        "pixel noise 0.1": lambda r, ref, other: np.clip(other + 0.1 * r.standard_normal(other.shape), 0, 1),
        "blurred (avg w/ mean)": lambda r, ref, other: 0.7 * other + 0.3 * DIGITS.mean(0),
        "only digits 0-4": lambda r, ref, other: DIGITS[load_digits().target < 5][r.permutation((load_digits().target < 5).sum())[:898]],
        "gaussian fit": lambda r, ref, other: np.clip(gaussian_fit(ref, len(other), r), 0, 1),
    }
    print(f"\n=== digits 64-d, pixels/16, n=898 per half, {REPEATS} repeats, median pairwise dist={scale:.2f}")
    print(f"{'candidate':<22}{'biased/fixed (ex02)':>22}{'unbiased/fixed':>22}{'unbiased/median':>22}")
    for cname, cfn in cands.items():
        vals = {k: [] for k in ("bf", "uf", "um")}
        for s in range(REPEATS):
            r = np.random.default_rng(2000 + s)
            ref, other = digits_split(r)
            c = cfn(r, ref, other)
            vals["bf"].append(mmd2_biased(ref, c, fixed))
            vals["uf"].append(mmd2_unbiased(ref, c, fixed))
            vals["um"].append(mmd2_unbiased(ref, c, scaled))
        cells = "".join(f"{np.mean(v):>13.5f} ±{np.std(v):.5f}" for v in vals.values())
        print(f"{cname:<22}{cells}")


def run_timing():
    print("\n=== cost of one MMD² evaluation (numpy, float64, 5 bandwidths)")
    r = np.random.default_rng(0)
    for n, d in [(1000, 2), (2000, 2), (5000, 2), (2000, 64)]:
        x, y = r.standard_normal((n, d)), r.standard_normal((n, d))
        t = time.perf_counter()
        mmd2_unbiased(x, y, doubling_bandwidths(5))
        print(f"n=m={n:>5}, d={d:>2}: {time.perf_counter() - t:.3f} s, "
              f"matrix {(2 * n) ** 2 * 8 / 1e6:.0f} MB")


if __name__ == "__main__":
    run_2d()
    run_digits()
    run_timing()
