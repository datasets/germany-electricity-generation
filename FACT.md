# Fact check: germany-electricity-generation

Claims to check: the README lede, "What stands out" and caveats, the `description` and the view.

Rebuild from the archive: `python3 scripts/build.py && git diff --stat data/` (must be unchanged).

Independent checks in `archive/smard-monthly.json` (MWh per month; timestamps are midnight Berlin time on the 1st): sum of filter 1223 (lignite) for 2015 about 133.8 TWh and 2025 67.2; 4069 (hard coal) 81.1 and 28.2; 1224 (nuclear) 2015 84.4, last non-zero month April 2023; 4068 (solar) 34.7 and 73.8; 4067 (onshore wind) 2025 106.8; 1225 (offshore) 2025 26.2; 4071 (gas) 2015 15.2; 410 (load) 2015 502.0, 2025 465.8. Gross gas 2015 about 61 TWh: DataHub electricity-mix (Ember), Germany 2015 gas 61.47.

Claims not in the data: the licence (archived SMARD data use page); the April 2023 closure of the last nuclear plants; gas scarcity in 2021-2022.
