"""Bourke Street's height above sea level, straight from the City of Melbourne's 2018 point cloud, without Plotlay.

    python3 python/check.py FOLDER_OF_LAS_TILES

For every 20 m along the street: the points within 8 m of its line, and the height a tenth of them lie below, which is
the road surface under trams, awnings and trees. Prints the crest, the lowest place and Spring Street, and the largest
difference from data/bourke-street-heights.csv. Needs numpy only.
"""
import csv
import glob
import os
import struct
import sys

import numpy as np

# the street's line in the cloud's own grid (GDA94 / MGA zone 55), and metres east of Elizabeth Street at each end
A, B, FROM, TO = (320259.265, 5812664.239), (321581.998, 5813180.673), -480, 940
HALF_WIDTH, STEP = 8, 20


def points(path):
    """x, y, z of a LAS tile, a few million points at a time."""
    with open(path, "rb") as f:
        head = f.read(375)
    if head[:4] != b"LASF":
        raise SystemExit(f"{path} is not a LAS file")
    start, = struct.unpack_from("<I", head, 96)
    size, = struct.unpack_from("<H", head, 105)
    count, = struct.unpack_from("<I", head, 107)
    if head[25] >= 4 and not count:
        count, = struct.unpack_from("<Q", head, 247)
    scale, offset = struct.unpack_from("<3d", head, 131), struct.unpack_from("<3d", head, 155)
    record = np.dtype({"names": ["x", "y", "z"], "formats": ["<i4"] * 3, "offsets": [0, 4, 8], "itemsize": size})
    raw = np.memmap(path, dtype=record, mode="r", offset=start, shape=(count,))
    for i in range(0, count, 2_000_000):
        part = raw[i:i + 2_000_000]
        yield [part[k].astype(float) * scale[n] + offset[n] for n, k in enumerate("xyz")]


def main(folder):
    tiles = sorted(glob.glob(os.path.join(folder, "**", "*.las"), recursive=True))
    if not tiles:
        raise SystemExit("No .las tiles there")
    length = np.hypot(B[0] - A[0], B[1] - A[1])
    ux, uy = (B[0] - A[0]) / length, (B[1] - A[1]) / length
    along, high = [], []
    for path in tiles:
        for x, y, z in points(path):
            dx, dy = x - A[0], y - A[1]
            s, off = dx * ux + dy * uy, dy * ux - dx * uy
            near = (np.abs(off) <= HALF_WIDTH) & (s >= -STEP / 2) & (s < length + STEP / 2)
            along.append(FROM + s[near] * (TO - FROM) / length)
            high.append(z[near])
    along, high = np.concatenate(along), np.concatenate(high)
    place = (np.floor(along / STEP + 0.5) * STEP).astype(int)
    height = {}
    for p in range(FROM, TO + 1, STEP):
        z = np.sort(high[place == p])
        height[p] = float(z[int(len(z) * 0.1)])

    west = max((p for p in height if p < 0), key=height.get)
    low = min(height, key=height.get)
    print(f"{len(tiles)} tiles, {len(high):,} points on the street")
    print(f"crest west of Elizabeth Street   {height[west]:5.1f} m at {west} m")
    print(f"lowest                           {height[low]:5.1f} m at {low} m")
    print(f"Spring Street                    {height[920]:5.1f} m at 920 m")
    print(f"down {height[west] - height[low]:.1f} m, then up {height[920] - height[low]:.1f} m")
    kept = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "data", "bourke-street-heights.csv")
    with open(kept, newline="") as f:
        rows = [(int(float(a)), float(b)) for a, b in list(csv.reader(f))[1:]]
    apart = max(rows, key=lambda r: abs(r[1] - height[r[0]]))
    print(f"largest difference from the table: {abs(apart[1] - height[apart[0]]):.2f} m at {apart[0]} m, of {len(rows)} places")


if __name__ == "__main__":
    if len(sys.argv) != 2:
        raise SystemExit(__doc__)
    main(sys.argv[1])
