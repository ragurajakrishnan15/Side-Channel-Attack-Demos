import matplotlib.pyplot as plt
import numpy as np
import random
import argparse
from datetime import datetime

NOISE_LEVEL = 0.1
POINT_DOUBLE_POWER = 1.0
POINT_ADD_POWER = 1.5
POWER_THRESHOLD = 1.3


def generate_random_key(length=64):
    return "".join(random.choice(["0", "1"]) for _ in range(length))


def binary_to_naf(binary_key):
    naf = []
    i = 0
    while i < len(binary_key):
        if binary_key[i] == "1":
            j = i
            while j < len(binary_key) and binary_key[j] == "1":
                j += 1
            if (j - i) % 2 == 1:
                naf.append("1")
            else:
                naf.append("-1")
            i = j
        else:
            naf.append("0")
            i += 1
    return "".join(naf)


def double_and_add_trace(key, noise_level=NOISE_LEVEL):
    trace = []
    for bit in key:
        trace.append(POINT_DOUBLE_POWER + random.uniform(-noise_level, noise_level))
        if bit == "1":
            trace.append(POINT_ADD_POWER + random.uniform(-noise_level, noise_level))
    return trace


def montgomery_ladder_trace(key, noise_level=NOISE_LEVEL):
    trace = []
    for bit in key:
        trace.append(POINT_DOUBLE_POWER + random.uniform(-noise_level, noise_level))
        trace.append(POINT_DOUBLE_POWER + random.uniform(-noise_level, noise_level))
        if bit == "1" and random.random() < 0.2:
            trace[-1] += 0.05
    return trace


def add_subtract_trace(key, noise_level=NOISE_LEVEL):
    naf_key = binary_to_naf(key)
    trace = []
    for digit in naf_key:
        trace.append(POINT_DOUBLE_POWER + random.uniform(-noise_level, noise_level))
        if digit == "1":
            trace.append(POINT_ADD_POWER + random.uniform(-noise_level, noise_level))
        elif digit == "-1":
            trace.append(POINT_ADD_POWER + random.uniform(-noise_level, noise_level))
    return trace


def simulated_scalar_mult(secret_key, algorithm="double_and_add", noise_level=NOISE_LEVEL):
    if algorithm == "double_and_add":
        return double_and_add_trace(secret_key, noise_level)
    elif algorithm == "montgomery_ladder":
        return montgomery_ladder_trace(secret_key, noise_level)
    elif algorithm == "add_subtract":
        return add_subtract_trace(secret_key, noise_level)
    else:
        raise ValueError(f"Unknown algorithm: {algorithm}")


def recover_key_from_trace(trace, threshold=POWER_THRESHOLD):
    recovered = ""
    i = 0
    while i < len(trace):
        if i < len(trace):
            if i + 1 < len(trace) and trace[i + 1] > threshold:
                recovered += "1"
                i += 2
            else:
                recovered += "0"
                i += 1
    return recovered


def analyze_key_similarity(original, recovered):
    min_len = min(len(original), len(recovered))
    matches = sum(original[i] == recovered[i] for i in range(min_len))
    similarity = matches / min_len * 100
    return {
        "matches": matches,
        "length": min_len,
        "similarity": similarity,
    }


def plot_trace(trace, original_key, recovered_key, algorithm, title=None):
    plt.figure(figsize=(14, 8))
    plt.plot(trace, marker=".", markersize=5, linewidth=1)
    plt.axhline(
        y=POWER_THRESHOLD,
        color="r",
        linestyle="--",
        alpha=0.7,
        label=f"Power Threshold ({POWER_THRESHOLD})",
    )
    for i in range(0, len(trace), 2):
        if i + 1 < len(trace) and trace[i + 1] > POWER_THRESHOLD:
            plt.axvspan(i, i + 1, color="lightgreen", alpha=0.3)
            plt.axvspan(i + 1, i + 2, color="lightsalmon", alpha=0.3)
        else:
            plt.axvspan(i, i + 1, color="lightblue", alpha=0.3)
    plt.ylabel("Power Consumption")
    plt.xlabel("Operation Index")
    plt.grid(True, alpha=0.3)
    similarity = analyze_key_similarity(original_key, recovered_key)
    if title:
        plt.title(title)
    else:
        plt.title(
            f"Simulated Power Trace for {algorithm.replace('_', ' ').title()} Algorithm\n"
            + f"Key Recovery: {similarity['similarity']:.1f}% accurate "
            + f"({similarity['matches']}/{similarity['length']} bits)"
        )
    sample_size = min(32, len(original_key))
    plt.figtext(
        0.5,
        0.01,
        f"Original key sample:  {original_key[:sample_size]}...\n"
        + f"Recovered key sample: {recovered_key[:sample_size]}...",
        ha="center",
        fontsize=10,
        bbox={"facecolor": "white", "alpha": 0.8, "pad": 5},
    )
    plt.tight_layout(rect=[0, 0.04, 1, 0.96])
    return plt


def main():
    parser = argparse.ArgumentParser(
        description="Simulate a Simple Power Analysis attack on ECC scalar multiplication"
    )
    parser.add_argument(
        "--key", type=str, help="Binary key to use (default: random)"
    )
    parser.add_argument(
        "--length",
        type=int,
        default=96,
        help="Length of random key to generate if no key provided",
    )
    parser.add_argument(
        "--algorithm",
        type=str,
        default="double_and_add",
        choices=["double_and_add", "montgomery_ladder", "add_subtract"],
        help="Scalar multiplication algorithm to simulate",
    )
    parser.add_argument(
        "--noise",
        type=float,
        default=NOISE_LEVEL,
        help="Noise level for power trace simulation (0.0-1.0)",
    )
    parser.add_argument("--save", action="store_true", help="Save the plot to a file")
    args = parser.parse_args()
    if args.key:
        secret_key = args.key
    else:
        secret_key = generate_random_key(args.length)
    print(f"Algorithm: {args.algorithm}")
    print(f"Key length: {len(secret_key)} bits")
    print(f"Original key: {secret_key}")
    power_trace = simulated_scalar_mult(secret_key, args.algorithm, args.noise)
    guessed_key = recover_key_from_trace(power_trace)
    similarity = analyze_key_similarity(secret_key, guessed_key)
    print(f"Recovered key: {guessed_key}")
    print(
        f"Similarity: {similarity['similarity']:.1f}% ({similarity['matches']}/{similarity['length']} bits)"
    )
    title = (
        f"Simple Power Analysis Attack on {args.algorithm.replace('_', ' ').title()} ECC Implementation"
    )
    plot = plot_trace(power_trace, secret_key, guessed_key, args.algorithm, title)
    if args.save:
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        filename = f"spa_attack_{args.algorithm}_{timestamp}.png"
        plot.savefig(filename, dpi=300)
        print(f"Plot saved to {filename}")
    plt.show()


if __name__ == "__main__":
    main()
