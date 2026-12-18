# BlackBerry KEY2 — LineageOS 24 RC6

Device: athena
Android: 17
Kernel: 4.19.325 CIP137-ST21

## Source publication

This directory contains the RC6 source publication,
verified patch files and a draft pinned manifest.

The manifest is not yet a verified clean-build release.
See publication-status.json for remaining blockers.

## Patch workflow

From the Android source root:

    python3 /path/to/source-rc6/apply-rc6-patches.py

After all checks pass:

    python3 /path/to/source-rc6/apply-rc6-patches.py --apply

Patches require their exact base commits.

## Build target

    source build/envsetup.sh
    lunch lineage_athena-cp2a-userdebug
    m bacon

Do not build until all source and external dependencies
listed in publication-status.json have been resolved.

Proprietary APKs and signing keys are not distributed here.

Upstream copyright and authorship remain with their
respective Android, LineageOS, kernel and device contributors.

No clean build from this published manifest has been verified.
