# SPDX-License-Identifier: Apache-2.0
# Copyright 2026 Carlos Ulisses Flores (Codex Hash Ltda.)
# Verifies both SHA-256 seals and every paper number that has an output key, offline, without the dataset.
# Recorded with charmbracelet/vhs from the repository root: vhs assets/demo/verify-light.tape
Output assets/demo/verify-light.gif
Set Shell "bash"
Set FontSize 16
Set Width 1300
Set Height 300
Set Padding 24
Set Theme "Builtin Light"
Set TypingSpeed 35ms
Env PS1 "$ "
Env PYTHONDONTWRITEBYTECODE "1"
Hide
Type "clear" Enter
Show
Type "# Verify both SHA-256 seals, then every paper number with an output key" Enter
Sleep 600ms
Type "python run_all.py --seals-only" Enter
Sleep 5s
Type "python verify_paper_numbers.py" Enter
Sleep 6s
