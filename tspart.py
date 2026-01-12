from __future__ import annotations

import argparse
from pathlib import Path
from typing import Sequence

import matplotlib.pyplot as plt
import numpy as np
from PIL import Image
from scipy.spatial.distance import pdist, squareform
from tsp_solver.greedy_numpy import solve_tsp


def sample_black_pixels(image_path: Path, count: int, seed: int | None) -> np.ndarray:
    image = Image.open(image_path).convert("1", dither=Image.NONE)
    pixels = np.array(image, dtype=np.uint8)
    black_indices = np.argwhere(pixels == 0)

    if black_indices.shape[0] < count:
        raise ValueError(
            f"Requested {count} points but only {black_indices.shape[0]} black pixels available."
        )

    rng = np.random.default_rng(seed)
    selection = rng.choice(black_indices.shape[0], size=count, replace=False)
    return black_indices[selection]


def solve_route(points: np.ndarray) -> list[int]:
    distances = pdist(points)
    distance_matrix = squareform(distances)
    return solve_tsp(distance_matrix)


def write_coordinates(path: Path, order: Sequence[int], points: np.ndarray) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", encoding="utf-8") as handle:
        handle.write(f"{len(order)}\n")
        for index in order:
            x, y = points[index][1], points[index][0]
            handle.write(f"{x} {y}\n")


def plot_route(points: np.ndarray, order: Sequence[int], save_path: Path | None, show: bool) -> None:
    ordered = [points[i] for i in order]
    plt.figure(figsize=(8, 10), dpi=120)
    plt.plot([p[1] for p in ordered], [p[0] for p in ordered], color="black", lw=1)
    plt.gca().invert_yaxis()
    plt.xticks([])
    plt.yticks([])

    if save_path:
        plt.savefig(save_path, bbox_inches="tight", pad_inches=0.1)

    if show:
        plt.show()
    else:
        plt.close()


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="Generate TSP art from an image.")
    parser.add_argument("image_path", nargs="?", default="Monalisa.png", type=Path,
                        help="Path to the input image.")
    parser.add_argument("-n", "--points", type=int, default=900,
                        help="Number of points to sample from the image.")
    parser.add_argument("--seed", type=int, default=None,
                        help="Optional random seed for reproducible sampling.")
    parser.add_argument("--coords-out", type=Path,
                        help="Optional path to write sampled coordinates.")
    parser.add_argument("--plot-out", type=Path,
                        help="Optional path to save the plotted route.")
    parser.add_argument("--no-show", action="store_true",
                        help="Skip showing the plot interactively.")
    return parser.parse_args()


def main() -> None:
    args = parse_args()
    image_path: Path = args.image_path

    if not image_path.exists():
        raise SystemExit(f"Image not found: {image_path}")

    try:
        points = sample_black_pixels(image_path, args.points, args.seed)
    except ValueError as exc:
        raise SystemExit(str(exc))

    order = solve_route(points)

    if args.coords_out:
        write_coordinates(args.coords_out, order, points)

    plot_route(points, order, args.plot_out, show=not args.no_show)


if __name__ == "__main__":
    main()
