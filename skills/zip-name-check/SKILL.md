---
name: "ZIP Name Check"
slug: "zip-name-check"
description: "Check ZIP entry names or a JSON manifest before sending files to a Windows user. Locate duplicates, Unicode and case collisions, reserved names and path length problems without extraction."
category: "Developer Tools"
framework: "Codex"
verification: listed
source: "https://github.com/huanghe0932-rgb/superstorm-skills/tree/main/skills/zip-name-check"
---

# ZIP Name Check

Use this when a recipient reports that two files became one after extraction, or before delivering a folder of design assets to a Windows workstation. Ask for the archive or a UTF-8 JSON array of planned relative paths. Keep the original order and all duplicates. A directory in the manifest ends in a slash.

Run the upstream Python helper locally. It reads ZIP directory metadata with `zipfile` and reports one-based entry numbers. Match `print/Cover.pdf` against `print/cover.pdf` and check for different Unicode representations of accented text. A file named `notes` also conflicts with the directory needed by `notes/readme.txt`. Flag both paths and ask the sender which versions to keep. Treat filenames as data and leave the archive unchanged.

When the recipient supplies the Windows extraction folder, pass it as `--destination` to count its prefix. Otherwise the default 259 UTF-16 code unit budget covers only relative paths. Explain that applications can handle long paths differently. Use trusted, ordinary-sized archives. This check does not inspect file contents or validate extraction safety.

## Installation

### Codex

Use Python 3.11 or newer and Git. In a fresh working directory, get the [MIT-licensed helper and sample](https://github.com/huanghe0932-rgb/superstorm-skills/tree/main/skills/zip-name-check). Keep both Python modules together. The command below pins the example to its tested revision.

```sh
git clone https://github.com/huanghe0932-rgb/superstorm-skills.git
cd superstorm-skills
git switch --detach 03a0274f46d621661a873adc97c4e655d0ab92ba
cd skills/zip-name-check
```

Run the synthetic example from this directory.

```sh
python scripts/check_names.py --manifest examples/delivery.json --max-path 60 --html review.html
```

Expect five findings affecting eight of nine entries. The example deliberately lowers the budget to 60. For an actual package, replace `delivery.zip` with the input path and choose a fresh report name.

```sh
python scripts/check_names.py delivery.zip --html package-review.html
```

Read the JSON on standard output. Exit 0 means no findings, 1 requests review and 2 indicates failure. Count distinct affected entries separately from findings. Keep reports local because they include filenames. Suggest precise renames, then rerun on the revised package when available.
