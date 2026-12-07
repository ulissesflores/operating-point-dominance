# SPDX-License-Identifier: Apache-2.0
# Copyright 2026 Carlos Ulisses Flores (Codex Hash Ltda.)
# Base image pinned by digest (multi-arch index of python:3.11-slim, read from the registry on 2026-12-01).
# Move the digest deliberately, together with a review of the tests that run in the image.
FROM python:3.11-slim@sha256:7032841967d07aa3353905945dc186901c89b6b319c61425f4439f677a4a8a34
WORKDIR /work
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt
COPY . .
# full replication (without multiseed): python run_all.py
CMD ["pytest", "tests/", "-q"]
