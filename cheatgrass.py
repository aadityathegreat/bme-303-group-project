"""Compare two cheatgrass establishment scenarios in a cellular automaton."""

import argparse
import csv
from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np
from matplotlib.colors import BoundaryNorm, ListedColormap
from matplotlib.patches import Patch


EMPTY, NATIVE, CHEATGRASS, LITTER = range(4)
STATE_NAMES = ("Bare ground", "Native perennial", "Cheatgrass", "Litter")
STATE_COLORS = ("#F3F0E5", "#216C53", "#CB651C", "#625A78")
GRID_SIZE = 40
STEPS = 120
SNAPSHOT_STEPS = (0, 4, 20, STEPS)
SEEDS = tuple(range(303, 323))
INITIAL_FRACTIONS = (0.62, 0.20, 0.08, 0.10)
NATIVE_ESTABLISHMENT = 0.07
NATIVE_MORTALITY = 0.08
LITTER_CLEARANCE = 0.55

# Per-neighbor probabilities. This is the only difference between scenarios.
SCENARIOS = {
    "Baseline": 0.45,
    "Reduced establishment": 0.20,
}
OFFSETS = (
    (-1, -1), (-1, 0), (-1, 1),
    (0, -1),            (0, 1),
    (1, -1),  (1, 0),   (1, 1),
)


def count_neighbors(grid, state):
    """Count neighbors of a given state, using a zero border to prevent wrapping."""
    rows, columns = grid.shape
    occupied = np.pad(grid == state, 1, constant_values=False)
    counts = np.zeros(grid.shape, dtype=np.uint8)
    for row_offset, column_offset in OFFSETS:
        row = 1 + row_offset
        column = 1 + column_offset
        counts += occupied[row:row + rows, column:column + columns]
    return counts


def advance(grid, cheatgrass_establishment, rng):
    """Read one grid and produce the next one without changing the input."""
    death, clearance, native_draw, cheatgrass_draw, tie = rng.random((5, *grid.shape))
    bare = grid == EMPTY
    native_neighbors = count_neighbors(grid, NATIVE)
    cheatgrass_neighbors = count_neighbors(grid, CHEATGRASS)

    # With n neighbors, the chance of at least one success is 1 - (1 - p)^n.
    native_arrives = native_draw < 1 - (1 - NATIVE_ESTABLISHMENT) ** native_neighbors
    cheatgrass_arrives = (
        cheatgrass_draw < 1 - (1 - cheatgrass_establishment) ** cheatgrass_neighbors
    )

    next_grid = grid.copy()
    next_grid[(grid == NATIVE) & (death < NATIVE_MORTALITY)] = EMPTY
    next_grid[grid == CHEATGRASS] = LITTER
    next_grid[(grid == LITTER) & (clearance < LITTER_CLEARANCE)] = EMPTY

    # Only sites that were already bare can recruit. A coin flip breaks ties.
    next_grid[bare & native_arrives & (~cheatgrass_arrives | (tie < 0.5))] = NATIVE
    next_grid[bare & cheatgrass_arrives & (~native_arrives | (tie >= 0.5))] = CHEATGRASS
    return next_grid


def simulate(initial_grid, cheatgrass_establishment, rng):
    """Return all state counts and selected grid snapshots for one run."""
    grid = initial_grid
    counts = np.empty((STEPS + 1, len(STATE_NAMES)), dtype=int)
    snapshots = {}
    for step in range(STEPS + 1):
        if step > 0:
            grid = advance(grid, cheatgrass_establishment, rng)
        counts[step] = np.bincount(grid.ravel(), minlength=len(STATE_NAMES))
        if step in SNAPSHOT_STEPS:
            snapshots[step] = grid.copy()
    return counts, snapshots


def run_experiment():
    """Use the same initial grid and random variates within each seed pair."""
    counts = {name: [] for name in SCENARIOS}
    example_grids = {}
    for seed in SEEDS:
        start_seed, update_seed = np.random.SeedSequence(seed).spawn(2)
        initial_rng = np.random.default_rng(start_seed)
        initial_grid = initial_rng.choice(
            len(STATE_NAMES), size=(GRID_SIZE, GRID_SIZE), p=INITIAL_FRACTIONS
        )
        for name, probability in SCENARIOS.items():
            history, snapshots = simulate(initial_grid, probability, np.random.default_rng(update_seed))
            counts[name].append(history)
            if seed == SEEDS[0]:
                example_grids[name] = snapshots
    return {name: np.stack(runs) for name, runs in counts.items()}, example_grids


def plot_grids(example_grids, output_dir):
    """Show time-matched snapshots from the first seed pair."""
    fig, axes = plt.subplots(2, len(SNAPSHOT_STEPS), figsize=(10.8, 6.1))
    fig.subplots_adjust(top=0.82, bottom=0.13, left=0.12, right=0.98, hspace=0.19, wspace=0.06)
    cmap = ListedColormap(STATE_COLORS)
    norm = BoundaryNorm(np.arange(len(STATE_NAMES) + 1) - 0.5, cmap.N)
    row_labels = ("Baseline", "Reduced\nestablishment")

    for row, (name, probability) in enumerate(SCENARIOS.items()):
        for column, step in enumerate(SNAPSHOT_STEPS):
            ax = axes[row, column]
            ax.imshow(example_grids[name][step], cmap=cmap, norm=norm, interpolation="nearest")
            ax.set_xticks([])
            ax.set_yticks([])
            for spine in ax.spines.values():
                spine.set_color("#B8B8B8")
            if row == 0:
                ax.set_title(f"Step {step}", fontsize=11, pad=9)
        axes[row, 0].set_ylabel(f"{row_labels[row]}\np = {probability:.2f}", fontsize=10, labelpad=11)

    fig.suptitle("Cheatgrass and native perennial cover over time", fontsize=18, y=0.965)
    fig.text(0.5, 0.895, f"Paired seed {SEEDS[0]} on a {GRID_SIZE} × {GRID_SIZE} grid",
             ha="center", fontsize=11)
    fig.legend([Patch(facecolor=color, edgecolor="#888888") for color in STATE_COLORS],
               STATE_NAMES, loc="lower center", bbox_to_anchor=(0.5, 0.025),
               ncol=len(STATE_NAMES), frameon=False, fontsize=11)
    fig.savefig(output_dir / "grid_snapshots.png", dpi=180)
    plt.close(fig)


def plot_counts(counts, output_dir):
    """Show the mean trajectory of each state across the paired replicates."""
    fig, axes = plt.subplots(1, 2, figsize=(10.8, 4.35), sharex=True, sharey=True)
    fig.subplots_adjust(top=0.74, bottom=0.23, left=0.10, right=0.975, wspace=0.12)
    line_colors = ("#6B6F73", STATE_COLORS[NATIVE], STATE_COLORS[CHEATGRASS], STATE_COLORS[LITTER])
    line_styles = ("--", "-", "-", ":")
    time = np.arange(STEPS + 1)

    for ax, (name, probability) in zip(axes, SCENARIOS.items()):
        means = counts[name].mean(axis=0)
        for state, label in enumerate(STATE_NAMES):
            ax.plot(time, means[:, state], label=label, color=line_colors[state],
                    linestyle=line_styles[state], linewidth=2.0)
        ax.set_title(f"{name} (p = {probability:.2f})", fontsize=12)
        ax.set_xlabel("Simulation step")
        ax.set_xlim(0, STEPS)
        ax.set_ylim(0, GRID_SIZE ** 2)
        ax.set_xticks(np.arange(0, STEPS + 1, 20))
        ax.set_axisbelow(True)
        ax.grid(axis="y", color="#E5E5E1")
        ax.spines[["top", "right"]].set_visible(False)

    axes[0].set_ylabel("Mean number of cells")
    fig.suptitle("How lower cheatgrass establishment changes cover", fontsize=18, y=0.965)
    fig.text(0.5, 0.848, f"Mean across {len(SEEDS)} paired runs per scenario",
             ha="center", fontsize=11)
    handles, labels = axes[0].get_legend_handles_labels()
    fig.legend(handles, labels, loc="lower center", bbox_to_anchor=(0.5, 0.025),
               ncol=len(STATE_NAMES), frameon=False, fontsize=11)
    fig.savefig(output_dir / "state_counts.png", dpi=180)
    plt.close(fig)


def write_counts(counts, output_dir):
    """Save per-run counts so the means and comparisons can be recomputed."""
    with (output_dir / "state_counts.csv").open("w", newline="", encoding="utf-8") as file:
        writer = csv.writer(file)
        writer.writerow(("scenario", "seed", "step", "bare_ground", "native_perennial",
                         "cheatgrass", "litter"))
        for name, runs in counts.items():
            for seed, history in zip(SEEDS, runs):
                for step, row in enumerate(history):
                    writer.writerow((name, seed, step, *row))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output-dir", type=Path, default=Path(__file__).resolve().parent / "results",
                        help="directory for both PNG figures and the count CSV")
    args = parser.parse_args()
    args.output_dir.mkdir(parents=True, exist_ok=True)

    counts, example_grids = run_experiment()
    plot_grids(example_grids, args.output_dir)
    plot_counts(counts, args.output_dir)
    write_counts(counts, args.output_dir)

    for name, runs in counts.items():
        mean_cheatgrass = runs[:, :, CHEATGRASS].mean(axis=0)
        peak_step = int(mean_cheatgrass.argmax())
        cover = 100 * runs[:, -1, :].mean(axis=0) / GRID_SIZE ** 2
        print(name)
        print(f"  Peak mean cheatgrass cover: {100 * mean_cheatgrass[peak_step] / GRID_SIZE ** 2:.1f}%"
              f" at step {peak_step}")
        print(f"  Mean cover at step {STEPS}:")
        for state, percent in zip(STATE_NAMES, cover):
            print(f"    {state:17s} {percent:5.1f}%")
    print(f"Saved figures and counts in {args.output_dir.resolve()}")


if __name__ == "__main__":
    main()
