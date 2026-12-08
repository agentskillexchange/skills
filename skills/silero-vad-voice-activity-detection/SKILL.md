---
name: "Silero VAD Pre-Trained Enterprise Voice Activity Detection"
slug: "silero-vad-voice-activity-detection"
description: "Silero VAD is a pre-trained enterprise-grade Voice Activity Detector that identifies speech segments in audio streams. It runs locally via PyTorch or ONNX Runtime with minimal resource requirements, making it ideal for real-time audio processing pipelines."
github_stars: 8604
verification: "security_reviewed"
source: "https://github.com/snakers4/silero-vad"
author: "Alexander Veysov"
category: "Media & Transcription"
framework: "Multi-Framework"
tool_ecosystem:
  github_repo: "snakers4/silero-vad"
  github_stars: 8604
---

# Silero VAD Pre-Trained Enterprise Voice Activity Detection

Silero VAD is a pre-trained enterprise-grade Voice Activity Detector that identifies speech segments in audio streams. It runs locally via PyTorch or ONNX Runtime with minimal resource requirements, making it ideal for real-time audio processing pipelines.

## Installation

Use an isolated Python environment with a compatible PyTorch installation and at least 1 GB of available RAM. Select a CPU build of PyTorch on CPU-only machines; check the [upstream dependency notes](https://github.com/snakers4/silero-vad#fast-start) before adding optional audio decoders.

```bash
pip install silero-vad
```

Verify model loading and timestamp generation using one second of synthetic 16 kHz silence, with no microphone or private recordings:

```python
import torch
from silero_vad import load_silero_vad, get_speech_timestamps

torch.set_num_threads(1)
model = load_silero_vad()
segments = get_speech_timestamps(torch.zeros(16000), model, sampling_rate=16000)
assert segments == [], segments
print("PASS: silence produced no speech segments")
```

This checks setup, not speech accuracy. Evaluate consented speech fixtures separately. The basic package accepts tensors; file-decoding helpers require the appropriate upstream audio extras and system dependencies. Record resolved package versions, keep recordings local, and remove only the evaluation environment when finished.

- Source: https://github.com/snakers4/silero-vad

## Source

- [Agent Skill Exchange](https://agentskillexchange.com/skills/silero-vad-voice-activity-detection/)
