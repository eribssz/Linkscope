"""Fails if a tracked file or a commit holds an email address other than a noreply one.

The logs of this repo are public, so it prints only where the address is, never the address.
"""
import re
import subprocess
import sys

EMAIL = re.compile(r"([A-Za-z0-9._%+-]+)@([A-Za-z0-9.-]+\.[A-Za-z]{2,})")
# Kotlin labels such as this@MainActivity.window look like addresses.
KOTLIN = {"this", "super", "return", "break", "continue"}


def git(*args):
    return subprocess.run(["git", *args], check=True, capture_output=True).stdout


def personal(text):
    for user, domain in EMAIL.findall(text):
        user, domain = user.lower(), domain.lower()
        if user in KOTLIN or user in ("noreply", "no-reply"):
            continue
        if domain == "users.noreply.github.com" or domain in ("example.com", "example.org"):
            continue
        return True
    return False


found = []
for name in git("ls-files", "-z").decode().split("\0"):
    if not name:
        continue
    if personal(name):
        found.append("a file name")
        continue
    data = git("show", f":{name}")
    if b"\0" in data:
        continue  # binary
    for number, line in enumerate(data.decode("utf-8", "replace").splitlines(), 1):
        if personal(line):
            found.append(f"{name}:{number}")

# Author, committer and message of every commit on this branch.
for entry in git("log", "-z", "--format=%h%n%ae%n%ce%n%B").decode("utf-8", "replace").split("\0"):
    commit, _, rest = entry.partition("\n")
    if personal(rest):
        found.append(f"commit {commit}")

for place in found:
    print(f"::error::Email address found in {place}")
print(f"{len(found)} place(s) with an email address")
sys.exit(1 if found else 0)
