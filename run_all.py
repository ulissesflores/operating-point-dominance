# SPDX-License-Identifier: Apache-2.0
# Copyright 2026 Carlos Ulisses Flores (Codex Hash Ltda.)
"""Replicate the published run end to end, in the documented order.

Purpose
-------
One command that checks the two seals, then runs data -> experiment -> forensics ->
figures -> run manifest. The multiseed study (step 4 of the replication protocol, about
25 min of CPU) and the section 6.7 no-weight arm (about 10 min of CPU) are opt-in.

Inputs
------
``configs/run.json`` and the public dataset (fetched and hash-checked by
``scripts/get_data.py``).

Outputs
-------
Regenerates ``output/`` and writes a new ``runs/<timestamp>/`` record. Re-running
rewrites the sealed figure files (PDF/SVG carry timestamps), so the sealed-run check of
a later invocation fails by design; compare content instead (see ``REPRODUCIBILITY.md``)
or pass ``--skip-seal-check``.

How to run
----------
``python run_all.py [--with-multiseed] [--with-noweight] [--skip-seal-check]`` or
``python run_all.py --seals-only`` to only verify the two seals.

Status
------
Registered pipeline (sealed run 20260704T204343Z) plus the optional post hoc arm of
paper section 6.7, which sits outside the sealed protocol.

Author
------
Carlos Ulisses Flores (Codex Hash Ltda.), ORCID 0000-0002-6034-7765.
Repository: https://github.com/ulissesflores/operating-point-dominance
"""

from __future__ import annotations

import argparse
import hashlib
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent

#: Seal files, relative to the repository root: (label, file).
SEALS = (
    ("sealed run 20260704T204343Z", Path("runs/20260704T204343Z/checksums.sha256")),
    ("v1.2.0 no-weight arm (section 6.7)", Path("output/v120/SHA256SUMS")),
)


def run(script: str, *args: str, cwd: Path = ROOT) -> None:
    """Run one pipeline step and abort the whole replication if it fails.

    Parameters
    ----------
    script : str
        Path of the script relative to ``scripts/``.
    *args : str
        Arguments forwarded to that script.
    cwd : Path, optional
        Working directory for the subprocess.
    """
    cmd = [sys.executable, str(ROOT / "scripts" / script), *args]
    print(f"\n=== {script} {' '.join(args)}")
    subprocess.run(cmd, check=True, cwd=cwd)


def check_seal(label: str, seal: Path) -> bool:
    """Verify every ``<sha256>  <path>`` line of a seal file against the files on disk.

    Parameters
    ----------
    label : str
        Human-readable name of the seal, used in the report.
    seal : Path
        Seal file, relative to the repository root. Paths inside it are relative to
        the repository root as well.

    Returns
    -------
    bool
        True when every listed file exists and matches its SHA-256.
    """
    failures = 0
    total = 0
    for line in (ROOT / seal).read_text(encoding="utf-8").splitlines():
        if not line.strip():
            continue
        digest, name = line.split(maxsplit=1)
        total += 1
        target = ROOT / name.strip().lstrip("*")
        ok = target.is_file() and hashlib.sha256(target.read_bytes()).hexdigest() == digest
        if not ok:
            failures += 1
            print(f"  FAILED  {name.strip()}")
    print(f"[seal] {label}: {total - failures}/{total} OK ({seal.as_posix()})")
    return failures == 0


def check_seals() -> bool:
    """Verify both seals: the sealed run and the v1.2.0 no-weight arm.

    Returns
    -------
    bool
        True when every seal verifies.
    """
    return all([check_seal(label, seal) for label, seal in SEALS])


def main() -> None:
    """Check the seals, then replicate the published run in the documented order."""
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument(
        "--with-multiseed", action="store_true", help="also run the 20-seed MLP study"
    )
    parser.add_argument(
        "--with-noweight",
        action="store_true",
        help="also run the post hoc no-weight arm of paper section 6.7 (about 10 min of CPU)",
    )
    parser.add_argument(
        "--skip-seal-check",
        action="store_true",
        help="do not verify the seals first (needed after a previous re-run in the same tree)",
    )
    parser.add_argument("--seals-only", action="store_true", help="only verify the two seals")
    args = parser.parse_args()

    if not args.skip_seal_check or args.seals_only:
        if not check_seals():
            sys.exit("[FAIL] a seal does not verify; see REPRODUCIBILITY.md before re-running")
        if args.seals_only:
            return

    run("get_data.py")
    run("run_experiment.py")
    run("verify_original_priorshift_bug.py")
    if args.with_multiseed:
        run("multiseed_mlp.py", "--n-seeds", "20")
    if args.with_noweight:
        run("v120/noweight_arm.py")
    run("make_figures.py")
    # make_run.py resolves paths relative to its own parent, run it from scripts/
    subprocess.run(
        [sys.executable, "make_run.py", "--note", "run_all replication"],
        check=True,
        cwd=ROOT / "scripts",
    )
    print("\n[OK] replication complete: see output/ and runs/")


if __name__ == "__main__":
    main()
