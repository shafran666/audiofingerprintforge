# AudioFingerprintForge (AFF)

Experimental open-source CLI for spectral audio matching and chapter alignment across media editions. Python, NumPy, SciPy and FFmpeg.

Prototype evidence: 22/22 song matches, seven manually confirmed interview locations, 37.13 s and 189 MiB peak Python RSS in one concert comparison. Not a general accuracy guarantee; packaged CLI still requires full validation.

## Usage
Build with `docker build -t aff ./audiofingerprintforge`. Run `docker run --rm aff aff selftest`. In a running app container use `aff analyze /media/reference.mkv /media/target.mkv --output /data/candidates.json`. Reference chapters required. Results are candidates, not verified chapter boundaries. Media is read-only. GUI, MKV writing and Jellyfin integration are not implemented.

## HAOS
Settings > Apps > Install app > Repositories: add this repository. Enable experimental apps if necessary. Install manually and keep Start on boot disabled. No web UI.
