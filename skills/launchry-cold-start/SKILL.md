---
name: "Launchry Product Demo Film"
slug: "launchry-cold-start"
description: "Turn one product feature into an editable OpenFilm demo with a visible starting state, user action, and result."
github_stars: 2
verification: "listed"
source: "https://github.com/SnapSnap-LLC/awesome-gpt-6-2-sol-videos"
author: "SnapSnap LLC"
category: "Image & Creative Automation"
framework: "Codex"
tool_ecosystem:
  github_repo: "snapsnap-llc/awesome-gpt-6-2-sol-videos"
  github_stars: 2
---

# Launchry Product Demo Film

Use this skill when you have a working feature, a release brief, and a screenshot
or recording of what happens after the user acts. It helps Codex plan a short
product demo around three beats. Show the starting screen, the action, and the
visible result. For a calendar feature, show an empty time slot, the scheduling
action, then the confirmed event. Give the viewer enough time to read the
confirmation with the sound off.

The public starter contains two HTML files and a fictional Dayfold calendar
example. Keep the files together, edit the copy in the scene, and replace the
interface and pointer path with your own authorized captures or graphics. Label
a prototype when you use one. Keep the timeline deterministic so opening the same
frame gives the same result. With OpenFilm installed, scrub the edited project
in OpenFilm Studio, then export an MP4. Verify that the export shows your own
input and the corresponding result.

## Installation

Install the original skill from the public repository. From a fresh working
directory, run:

```bash
git clone https://github.com/SnapSnap-LLC/awesome-gpt-6-2-sol-videos.git
mkdir -p ~/.agents/skills
cp -R awesome-gpt-6-2-sol-videos/skills/launchry-cold-start ~/.agents/skills/
```

This copies the skill and its assets into the Codex skill directory. Start a
Codex session, choose the skill, and give it the feature brief and one capture.
Use the copy of the skill in the upstream repository for its full instructions
and example assets.

## Source and example

- [Open-source skill and editable files](https://github.com/SnapSnap-LLC/awesome-gpt-6-2-sol-videos/tree/562c508093b535804fa30d75c0f8e01d63c8e3ce/skills/launchry-cold-start)
- [Apache-2.0 starter and reference rights notice](https://github.com/SnapSnap-LLC/awesome-gpt-6-2-sol-videos/blob/562c508093b535804fa30d75c0f8e01d63c8e3ce/NOTICE)
- [Watch the Launchry product demo film](https://launchry.dev/skills/launchry-cold-start)
