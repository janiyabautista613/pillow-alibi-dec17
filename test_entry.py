# SPDX-License-Identifier: MIT
"""Validate the entry against the competition gate: 1-160 UTF-8 chars."""

import importlib.util
import pathlib

spec = importlib.util.spec_from_file_location(
    "main", pathlib.Path(__file__).with_name("main.py")
)
module = importlib.util.module_from_spec(spec)
spec.loader.exec_module(module)

line = module.LINE
assert isinstance(line, str), "entry must be text"
assert 1 <= len(line) <= 160, f"length {len(line)} outside 1..160"
assert line.strip(), "entry must not be only whitespace"
assert "\n" not in line, "entry must be one line"
line.encode("utf-8")  # must be UTF-8 encodable
print(f"PASS: {len(line)} chars, {len(line.split())} words")
print(line)
