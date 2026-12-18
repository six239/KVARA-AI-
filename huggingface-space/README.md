---
title: KVARA Video Generator
emoji: 🎬
colorFrom: purple
colorTo: indigo
sdk: gradio
sdk_version: 5.49.1
app_file: app.py
python_version: "3.10"
hardware: zero
---

# KVARA Video Generator

A text-to-video prototype for KVARA AI using the open Wan 2.1 1.3B Diffusers model and Hugging Face ZeroGPU.

## Notes

- Generates short 480p clips (about 2.5 seconds) to keep GPU use limited.
- ZeroGPU has a daily usage quota and a queue. Generation is not unlimited or guaranteed to be free forever.
- This Space does not configure paid GPU hardware or a paid fallback.
- The first launch downloads model weights and may take a while.
- Model: [Wan-AI/Wan2.1-T2V-1.3B-Diffusers](https://huggingface.co/Wan-AI/Wan2.1-T2V-1.3B-Diffusers), Apache-2.0 license.

## Setup

Create a new Hugging Face Space, choose Gradio, select ZeroGPU hardware, then upload README.md, app.py, and requirements.txt from this folder.
