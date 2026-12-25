"""Recheck selected public results offline. Inputs stay outside the Git tree."""
from argparse import ArgumentParser
from collections import Counter
from hashlib import md5, sha256
from itertools import permutations
from pathlib import Path
import json
import math
import struct
import zlib


def require(test, reason):
    if not test:
        raise ValueError(reason)


def questionnaire(path):
    from io import BytesIO
    from openpyxl import load_workbook

    raw = path.read_bytes()
    print("R01 SHA-256", sha256(raw).hexdigest())
    book = load_workbook(BytesIO(raw), read_only=True, data_only=True)
    rows = [r for r in list(book["Answers"].values)[1:] if r[2] is not None]
    book.close()
    require(Counter(r[2] for r in rows) == {0: 5, 1: 5, 2: 5}, "check group column")
    keys = ["Condition 1", "Condition 2", "Condition 3", "No preference"]
    votes = [(row[2], [keys.index(v) for v in row[91:95]]) for row in rows]

    def tally(order):
        output = [[0] * 4 for _ in range(4)]
        for group, choices in votes:
            for question, pos in enumerate(choices):
                mapped = order[group][pos] if pos < 3 else 3
                output[question][mapped] += 1
        return output

    print("R01 by position", tally([[0, 1, 2]] * 3))
    # The target constraints come from Fig. 6. This is a consistency check.
    matches = []
    for orders in permutations(list(permutations(range(3))), 3):
        c = tally(orders)
        if (c[2][0] == 10 and c[3][2] == 6 and c[3][0] == 5
                and c[1][0] == c[1][1] + 1 and c[0][0] == c[0][1] + 2):
            matches.append((["".join("ULC"[i] for i in order) for order in orders], c))
    print("R01 matches (U,L,C,none)", matches)
    require(len(matches) == 1, "ordering ambiguity")


def manifests(folder):
    files = list(folder.rglob("*_manifest.json"))
    require(len(files) == 35, "expected 35 manifests from the G03 snapshot")
    counts, gestures, frames, seen = Counter(), Counter(), 0, set()
    for path in files:
        m = json.loads(path.read_bytes())
        region, trials = m["body_region"], m["trials"]
        key = (region, m["participant_id"])
        require(key not in seen, "duplicate manifest")
        seen.add(key)
        require(len(trials) == m["num_trials"], "trial count mismatch")
        f = sum(t["frame_count"] for t in trials)
        require(f == m["num_frames_total"], "frame count mismatch")
        counts[region, len(trials)] += 1
        frames += f
        gestures.update(t["gesture_label"] for t in trials)
    print("R22 counts", dict(counts), "frames", frames, "trials", sum(gestures.values()))
    print("R22 gestures", dict(sorted(gestures.items())))


def mat_file(path):
    # Only parse the fixed MATLAB 5.0 file published as Figshare file 58742977.
    raw = path.read_bytes()
    require(len(raw) == 107690 and md5(raw, usedforsecurity=False).hexdigest()
            == "88114dd16ff23d627340c5764599e127", "unexpected X08 version")
    pos = 128
    cells = {}
    while pos < len(raw):
        kind, size = struct.unpack_from("<II", raw, pos)
        require(kind == 15, "expected miCOMPRESSED")
        buf = zlib.decompress(raw[pos + 8:pos + 8 + size])
        pos += 8 + size
        offset, fields = 8, []
        for _ in range(3):
            tag, n = struct.unpack_from("<II", buf, offset)
            small = tag >> 16
            if small:
                fields.append(buf[offset + 4:offset + 4 + small])
                offset += 8
            else:
                fields.append(buf[offset + 8:offset + 8 + n])
                offset += 8 + 8 * ((n + 7) // 8)
        flags, dims, name = fields
        require(flags[0] == 1, "expected mxCELL_CLASS")
        cells[name.decode("ascii")] = struct.unpack("<ii", dims)
    print("R05 MATLAB cell arrays", cells)


def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("--xlsx", type=Path, help="R01 answers.xlsx (requires openpyxl)")
    parser.add_argument("--vr", type=Path, help="G03 root containing 35 *_manifest.json files")
    parser.add_argument("--mat", type=Path, help="X08 predata.mat")
    args = parser.parse_args()
    for label, m, t, u in [("FNA", 590, 138, 163), ("FSA", 393, 216, 269)]:
        print("R51", label, f"{(m + t / 2) / (m + t + u):.1%}")
    for name, back, forward in [("by robot", 33, 21), ("printed total", 32, 21)]:
        chi = (back - forward) ** 2 / (back + forward)
        print("R07", name, f"chi2={chi:.3f}, p={math.erfc(math.sqrt(chi / 2)):.3f}")
    print("R42 partial eta squared", round(9.607 / (9.607 + 19), 3))
    for path, check in [(args.xlsx, questionnaire), (args.vr, manifests), (args.mat, mat_file)]:
        if path is not None:
            check(path)


if __name__ == "__main__":
    main()
