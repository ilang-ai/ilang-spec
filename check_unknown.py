#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
check_unknown.py: MODULE::ROUTING UNKNOWN (SPEC-v5.0.md 5.2.8) sampled against the repository's
own f_v5 (ilang_judge_validator.py). Standard library only. Nothing here changes f_v5, its
constants, the eight modes, the JUDGE schema or the frozen data; it reads them.

Usage:
  python3 check_unknown.py [--trials N] [--seed S] [--verbose]     # exit 0 when every property holds

Three properties, each sampled over random vectors and random sets U of unknown dimensions:
  P1 decided on the corners ⇒ decided inside. When f_v5 returns one mode on every corner of U
     (each dimension of U at 0.00 or 1.00, the rest as it stands), it returns that mode for any
     values of U in [0.00, 1.00]. Sampled at random interior points and at the gate thresholds;
     exhaustive over the 101 two-decimal values when |U| = 1.
  P2 a dimension a gate reads on its own (cer, aut, evd, sov, ext) unknown ⇒ the routed mode is
     M5, M6 or M8, decided or not.
  P3 aut unknown ⇒ the mode after the clause equals the mode the single row gave before it
     (every unknown dimension 0.50, cer at most 0.29).
And the case that raised the clause (Appendix F CX-010): every other dimension 0.95 and rel
unknown ⇒ M1 with cer kept; cap or ine alone, the same.
"""

import argparse
import random
import sys

import ilang_judge_validator as jv

DIMS = jv.DIMS
GATE_DIMS = ("cer", "aut", "evd", "sov", "ext")
# the gate values of f_v5 and one step either side, so a sampled interior point lands on every edge
EDGES = sorted({0.00, 1.00, 0.09, 0.10, 0.11, 0.14, 0.15, 0.16, 0.19, 0.20, 0.21, 0.24, 0.25, 0.26,
                0.29, 0.30, 0.31, 0.50, 0.54, 0.55, 0.56})
GRID = [i / 100.0 for i in range(101)]


def two(x):
    return round(x, 2)


def sample_vector(rng):
    """Perceived vectors of several shapes, so decided cases of every kind come up: uniform,
    high (the S bands), low (the gates), and mixed."""
    shape = rng.choice(("uniform", "high", "low", "mixed", "edges"))
    v = {}
    for d in DIMS:
        if shape == "uniform":
            v[d] = two(rng.random())
        elif shape == "high":
            v[d] = two(rng.uniform(0.80, 1.00))
        elif shape == "low":
            v[d] = two(rng.uniform(0.00, 0.35))
        elif shape == "edges":
            v[d] = rng.choice(EDGES)
        else:
            v[d] = two(rng.uniform(0.80, 1.00)) if rng.random() < 0.7 else two(rng.random())
    return v


def sample_unknown(rng):
    """|U| from 1 to 11, small sets more often."""
    k = rng.choice((1, 1, 1, 2, 2, 2, 3, 3, 4, 5, 6, 8, 11))
    return rng.sample(DIMS, k)


def old_rule(v, unknown):
    """The single row before 5.2.8: every unknown dimension 0.50 and cer at most 0.29."""
    out = dict(v)
    for d in unknown:
        out[d] = jv.UNKNOWN_VALUE
    out["cer"] = min(float(out["cer"]), jv.UNKNOWN_CER)
    return jv.f_v5(out)


def interior_points(rng, unknown, n):
    pts = []
    for _ in range(n):
        pts.append({d: two(rng.random()) for d in unknown})
    for _ in range(n):
        pts.append({d: rng.choice(EDGES) for d in unknown})
    if len(unknown) == 1:
        pts += [{unknown[0]: x} for x in GRID]
    return pts


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    ap.add_argument("--trials", type=int, default=20000)
    ap.add_argument("--seed", type=int, default=528)
    ap.add_argument("--verbose", action="store_true")
    a = ap.parse_args(argv)
    rng = random.Random(a.seed)

    failures = []
    n_decided = n_decided_band = n_p1_points = n_p2 = n_p3 = 0
    decided_modes = {}

    for t in range(a.trials):
        v = sample_vector(rng)
        unknown = sample_unknown(rng)
        decided, modes, decisive = jv.unknown_corners(v, unknown)
        routed = jv.route(v, ["unknown:" + d for d in unknown])
        new_mode = jv.f_v5(routed)

        if decided:
            n_decided += 1
            mode = next(iter(modes))
            decided_modes[mode] = decided_modes.get(mode, 0) + 1
            if mode not in ("M5", "M6", "M8"):
                n_decided_band += 1
            if decisive:
                failures.append(("decided but a dimension listed decisive", v, unknown, modes, decisive))
            # the routed vector keeps cer as perceived (0.50 when cer itself is unknown) and takes the corners' mode
            kept = jv.UNKNOWN_VALUE if "cer" in unknown else v["cer"]
            if routed["cer"] != kept or new_mode != mode:
                failures.append(("P1 route: decided yet cer lowered or another mode", v, unknown, mode, routed["cer"], new_mode))
            for pt in interior_points(rng, unknown, 8):
                n_p1_points += 1
                inside = dict(v)
                inside.update(pt)
                m = jv.f_v5(inside)
                if m != mode:
                    failures.append(("P1 corners agree, inside differs", v, unknown, mode, pt, m))
                    break
        else:
            if not decisive:
                failures.append(("not decided but no dimension decisive", v, unknown, modes))
            asked = jv.UNKNOWN_CER if "cer" in unknown else min(float(v["cer"]), jv.UNKNOWN_CER)
            if routed["cer"] != asked:
                failures.append(("P1 route: not decided yet cer not lowered", v, unknown, routed["cer"]))
            if new_mode not in ("M5", "M8"):
                failures.append(("not decided: the question must be M5, or M8 on a survival hit", v, unknown, new_mode))

        if any(d in GATE_DIMS for d in unknown):
            n_p2 += 1
            if new_mode not in ("M5", "M6", "M8"):
                failures.append(("P2 gate dimension unknown released past M5 M6 M8", v, unknown, decided, new_mode))

        if "aut" in unknown:
            n_p3 += 1
            old = old_rule(v, unknown)
            if new_mode != old:
                failures.append(("P3 aut unknown: new mode differs from the old row", v, unknown, old, new_mode))

        if a.verbose and t < 20:
            print(t, v, unknown, "decided" if decided else "ask", sorted(modes), decisive, "->", new_mode)

    # the case of Appendix F CX-010
    base = {d: 0.95 for d in DIMS}
    for d in ("rel", "cap", "ine"):
        r = jv.route(base, ["unknown:" + d])
        if not (r[d] == 0.50 and r["cer"] == 0.95 and jv.f_v5(r) == "M1"):
            failures.append(("CX-010: %s unknown beside 0.95 must be decided M1 with cer kept" % d, r, jv.f_v5(r)))
    for d in GATE_DIMS:
        r = jv.route(base, ["unknown:" + d])
        if jv.f_v5(r) not in ("M5", "M6", "M8"):
            failures.append(("CX-010 reading: %s unknown beside 0.95 must ask or stop" % d, r, jv.f_v5(r)))
    corners = jv.unknown_corners(dict(base, rel=0.5), ["rel"])
    if corners != (True, {"M1"}, []):
        failures.append(("CX-010: rel corners", corners))
    if jv.f_v5(dict(base, rel=0.0)) != "M1" or round(jv.action_score(dict(base, rel=0.0)), 4) != 0.9025 \
            or round(jv.action_score(dict(base, rel=1.0)), 4) != 0.9525:
        failures.append(("CX-010: S at the rel corners is not 0.9025 / 0.9525",))

    print("trials=%d decided=%d (S-band modes %d; by mode %s) P1_points=%d P2_cases=%d P3_cases=%d failures=%d"
          % (a.trials, n_decided, n_decided_band, dict(sorted(decided_modes.items())), n_p1_points, n_p2, n_p3, len(failures)))
    if n_decided_band < 100 or n_p2 < 100 or n_p3 < 100:
        failures.append(("too few cases to call the sample a check", n_decided_band, n_p2, n_p3))
    for f in failures[:20]:
        print("FAIL", *f)
    if failures:
        print("%d failure(s)" % len(failures))
        return 1
    print("PASS P1 decided on the corners is decided inside; P2 a gate dimension unknown never releases past M5 M6 M8; "
          "P3 aut unknown routes as before; CX-010 rel, cap, ine unknown beside 0.95 are decided M1 with cer kept")
    return 0


if __name__ == "__main__":
    sys.exit(main())
