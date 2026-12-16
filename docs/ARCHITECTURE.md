# Architecture

AudioFingerprintForge is a CLI-first toolkit for audio-based media analysis.

## Processing pipeline

1. Read reference chapters using FFprobe.
2. Extract normalized audio using FFmpeg.
3. Generate spectral features in bounded-memory chunks.
4. Match multiple audio anchors using FFT cross-correlation.
5. Estimate individual chapter offsets.
6. Assign heuristic confidence levels.
7. Export candidate chapter timestamps.

## Dependencies

- Python
- NumPy
- SciPy
- FFmpeg
- FFprobe
- Chromaprint
- Docker

Chromaprint is available in the environment but is not yet integrated
as an independent matching engine.

## Safety

Source recordings are mounted read-only.
Analysis does not modify media files.
Candidate timestamps require review before application.

## Deployment

The application supports containerized CLI execution.
Home Assistant OS integration is experimental.
