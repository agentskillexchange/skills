---
name: "itwalks Walking Robots"
slug: "itwalks"
description: "Find a walking gait for a small legged robot with hobby servos in a MuJoCo simulation, test it in 100 varied worlds, and write a 3D page, a video and the program for an Arduino, ESP32 or Raspberry Pi Pico. Use it when somebody asks a coding agent for a small walking robot, or has a MuJoCo or URDF file that needs a gait."
verification: "listed"
source: "https://github.com/abdumutalipabay0/itwalks"
author: "abdumutalipabay0"
category: "Developer Tools"
framework: "Claude Code"
tool_ecosystem:
  github_repo: "abdumutalipabay0/itwalks"
---

# itwalks Walking Robots

itwalks is an MIT-licensed skill with a command line tool in Python. Somebody asks a coding agent for a small walking robot with hobby servos, for example a cat with eight MG90S. The agent draws the body as a MuJoCo file, a URDF or a short JSON file. itwalks then searches for a gait in MuJoCo, tests it and writes the files that the person needs to look at the robot and to start building it.

It is made for small robots with legs: dogs, hexapods, spiders, crabs, lizards and bipeds. It is not for wheels, robot arms, drones or full-size humanoids, and it does not use ROS.

## What This Skill Covers

- **Check a body**: `check` draws a picture and reports the feet, the weight and legs that cut into each other.
- **Find a gait**: `walk` searches with CMA-ES on the processor of a laptop, without a GPU. One search takes from 35 seconds to 14 minutes, two legs longest.
- **Test the gait**: 100 simulated worlds with weak servos, loose gears, a slippery floor and a sagging battery. The answer is "WALKS", "WALKS, WITH PROBLEMS" or "DOES NOT WALK", and it names each problem.
- **Write the files**: a 3D page that works offline, a video, a parts list, and a program for an Arduino, ESP32 or Raspberry Pi Pico.
- **Start from a finished robot dog**: `dog` writes a project for a dog with twelve standard servos: print files, shopping list, wiring, a build guide with 17 steps and the program for an ESP32. When somebody asks for longer legs or a camera, it changes the parts, looks for collisions and finds a new gait.
- **Look up a servo**: `servo` reads a table of 69 hobby servos that says where each number comes from.

## Workflow

The agent runs these commands in the folder of the installed upstream skill. This catalog entry has no scripts of its own.

```bash
uv run scripts/itwalks.py servo MG90S
uv run scripts/itwalks.py dog --servo DS3225
uv run scripts/itwalks.py check robot.xml --servo MG90S
uv run scripts/itwalks.py walk robot.xml --servo MG90S --power "4 AA NiMH"
```

If the test finds a problem, change the body and not the gait: bring the feet closer, take off weight, or choose a stronger servo or battery. Then run `check` and `walk` again.

`exam robot.xml controller.py --trust` gives the same test to a controller that somebody wrote. It runs that Python file, so read a file from a stranger first. Without `--trust` it refuses.

## Installation

For Claude Code, copy the upstream skill from this reviewed commit. The revision includes the dependency locks and checked dog-download references inspected for this entry:

```bash
git clone https://github.com/abdumutalipabay0/itwalks.git
git -C itwalks checkout --detach e509c13653d6fe9655807700ae59788bfc49fabf
mkdir -p ~/.claude/skills
cp -R itwalks/skills/itwalks ~/.claude/skills/itwalks
```

Run the workflow commands from `~/.claude/skills/itwalks`. Git is required for this installation; Node is not.

Alternatively, `npx skills add abdumutalipabay0/itwalks` or the Claude Code plugin (`/plugin marketplace add abdumutalipabay0/itwalks`, then `/plugin install itwalks@itwalks`) installs from upstream without the commit pin above; these alternatives may change as upstream changes.

- Source: https://github.com/abdumutalipabay0/itwalks

## Requirements and Limits

- For runtime, either uv or Python 3.11 or newer with `mujoco`, `numpy` and `pillow`. On the first run uv downloads these packages from PyPI, in exact versions with checksums. `dog` also needs `manifold3d` and, when the dog project is not available in a local clone, downloads it from the project's own GitHub Pages site. It then executes the project's Python code with your user privileges. At the pinned revision above, the downloaded ZIP is checked against the bundled SHA256 reference before unpacking; that integrity check is not a sandbox. The `exam --trust` gate applies to external controllers, not to `dog`. Without `ffmpeg` the video is a GIF. No account and no API key.
- Simulation only. Nobody has built one of these robots yet, so a good result is a reason to build a prototype, not a promise.
- The program for the dog runs in Espressif's ESP32 emulator. The board programs for other robots are compiled on a PC and run against simulated servos. None of them has run on a real board.
- The skill has only been run in Claude Code.
- In the project's own test Claude designed 24 robots with the skill and 24 without it. In simulation 23 and 21 of them passed, which did not detect a statistically significant difference (p = 0.63).

## Documentation

- [Repository and README](https://github.com/abdumutalipabay0/itwalks)
- [Seven example robots in 3D](https://abdumutalipabay0.github.io/itwalks/)
- [Test results, bad ones too](https://github.com/abdumutalipabay0/itwalks/tree/main/validation)
