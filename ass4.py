import numpy as np
import matplotlib.pyplot as plt
from copy import deepcopy
import random
import math

# --- Load scrambled image ---
# Suppose scrambled_image is an NxN grid of image tiles (use scrambled_lena.mat in real case)
def create_scrambled_image(n=4):
    img = plt.imread('lena.png')
    img = img[:256, :256]  # crop for simplicity
    tiles = np.array_split(img, n, axis=0)
    tiles = [np.array_split(row, n, axis=1) for row in tiles]
    flat_tiles = [tile for row in tiles for tile in row]
    np.random.shuffle(flat_tiles)
    return flat_tiles, n

# --- Reconstruct image from tiles ---
def reconstruct_image(tiles, n):
    rows = [np.concatenate(tiles[i*n:(i+1)*n], axis=1) for i in range(n)]
    return np.concatenate(rows, axis=0)

# --- Energy Function ---
def energy_function(tiles, n):
    energy = 0
    for i in range(n):
        for j in range(n):
            idx = i*n + j
            if j < n-1:  # right neighbor
                energy += np.sum(np.abs(tiles[idx][:, -1] - tiles[idx+1][:, 0]))
            if i < n-1:  # bottom neighbor
                energy += np.sum(np.abs(tiles[idx][-1, :] - tiles[idx+n][0, :]))
    return energy

# --- Generate Neighbor by Swapping Two Tiles ---
def generate_neighbor(tiles):
    new_tiles = deepcopy(tiles)
    a, b = random.sample(range(len(tiles)), 2)
    new_tiles[a], new_tiles[b] = new_tiles[b], new_tiles[a]
    return new_tiles

# --- Simulated Annealing Core ---
def simulated_annealing(tiles, n, T=1000, cooling_rate=0.995):
    current = tiles
    current_energy = energy_function(current, n)
    best = current
    best_energy = current_energy

    while T > 1:
        new_state = generate_neighbor(current)
        new_energy = energy_function(new_state, n)
        deltaE = new_energy - current_energy

        if deltaE < 0 or random.random() < math.exp(-deltaE / T):
            current = new_state
            current_energy = new_energy

        if current_energy < best_energy:
            best = current
            best_energy = current_energy

        T *= cooling_rate

    return best, best_energy

# --- Run Program ---
tiles, n = create_scrambled_image(4)
best_tiles, best_energy = simulated_annealing(tiles, n)

result = reconstruct_image(best_tiles, n)
plt.imshow(result)
plt.title("Reconstructed Image using Simulated Annealing")
plt.show()
