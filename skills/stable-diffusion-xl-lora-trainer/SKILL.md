---
name: "Stable Diffusion XL LoRA Trainer"
slug: "stable-diffusion-xl-lora-trainer"
description: "Fine-tune Stable Diffusion XL models with LoRA adapters using the diffusers library and Kohya-ss training scripts. Manages dataset preparation, training configuration, and checkpoint merging for custom image generation."
github_stars: 27135
verification: "security_reviewed"
source: "https://github.com/Stability-AI/generative-models"
author: "Stability AI"
category: "Image & Creative Automation"
framework: "Custom Agents"
tool_ecosystem:
  github_repo: "Stability-AI/generative-models"
  github_stars: 27135
---

# Stable Diffusion XL LoRA Trainer

Fine-tune Stable Diffusion XL models with LoRA adapters using the diffusers library and Kohya-ss training scripts. Manages dataset preparation, training configuration, and checkpoint merging for custom image generation.

## Installation

Install or set up from the source-backed instructions:

git clone https://github.com/Stability-AI/generative-models.git
cd generative-models
python3 -m venv .pt2
source .pt2/bin/activate
pip3 install torch torchvision torchaudio --index-url https://download.pytorch.org/whl/cu118
pip3 install -r requirements/pt2.txt
pip3 install .
pip3 install -e git+https://github.com/Stability-AI/datapipelines.git@main#egg=sdata

- Source: https://github.com/Stability-AI/generative-models

## Source

- [Agent Skill Exchange](https://agentskillexchange.com/skills/stable-diffusion-xl-lora-trainer/)
