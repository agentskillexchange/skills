---
name: "Build and verify small Android APKs on the phone with Buddy"
slug: "build-verify-small-android-apks-on-phone-with-buddy"
description: "Use Buddy’s android-app skill to build a plain-Java APK on the phone, hand installation to the user, and verify the installed version."
verification: "security_reviewed"
source: "https://github.com/ghorbelhamdi/buddy-android/tree/ee230f712807dba4f18916433cc5a046cb58097d/linux/android-app"
author: "ghorbelhamdi"
publisher_type: "individual"
category: "Developer Tools"
framework: "Custom Agents"
---

# Build and verify small Android APKs on the phone with Buddy

Use Buddy’s android-app skill to build a plain-Java APK on the phone, hand installation to the user, and verify the installed version.

## Prerequisites

Buddy on 64-bit Android 11+; enabled built-in Linux tools; supported agent; bundled android-app scripts; install_apk, wait_for_install, open_app and read_screen phone tools

## Installation

Install or set up from the source-backed instructions:

Install Buddy from the official upstream APK release or its documented F-Droid listing on 64-bit Android 11+. Complete its setup guide, select and authenticate a supported agent as needed, and enable Linux tools in the chat. Use the bundled android-app skill at $HOME/.buddy/work/.claude/skills/android-app; keep setup-toolchain.sh and build-apk.sh beside it. Follow the pinned documentation for this reviewed revision; confirm installed instructions match. Initial toolchain setup downloads about 400 MB and may take up to ten minutes. Run the setup script, create a plain-Java project, build it, and leave the final Android installer confirmation to the user. No desktop, Gradle, root or adb is required for this build recipe.

- Source: https://github.com/ghorbelhamdi/buddy-android/tree/ee230f712807dba4f18916433cc5a046cb58097d/linux/android-app

## Documentation

- https://github.com/ghorbelhamdi/buddy-android/tree/ee230f712807dba4f18916433cc5a046cb58097d/linux/android-app/SKILL.md

## Source

- [Agent Skill Exchange](https://agentskillexchange.com/skills/build-verify-small-android-apks-on-phone-with-buddy/)
