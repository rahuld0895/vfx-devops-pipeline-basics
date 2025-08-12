# VFX DevOps Pipeline Basics

This repository explains a typical VFX production pipeline and the role of DevOps in supporting it.

## VFX Pipeline Stages

- Pre-production
- Asset Creation
- Animation
- Lighting & Rendering
- Compositing
- Delivery

## DevOps Role in VFX

DevOps teams automate render jobs, manage storage, monitor systems, and integrate cloud services to keep production running smoothly.

## Diagram

![VFX Pipeline Diagram](diagrams/vfx-pipeline.png)

## Image Sequence Scanner Script

A Python tool to scan folders for image sequences and report frame count, resolution, and total size.

Run it with:

```bash
python scripts/sequence_scanner.py

