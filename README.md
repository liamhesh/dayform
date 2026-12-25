# Dayform

Dayform is a habit and life tracker built as a single HTML file. The live app is at https://liamhesh.github.io/dayform/

## Publishing a new build

Run `scripts/publish.sh path/to/new-build.html "short label"` to replace `index.html` and push. GitHub Pages redeploys in about a minute.

Your data stays in your browser's localStorage and never goes into this repo. To move to a new web address, use Settings > Backup > "Download a backup" on the old copy, then "Restore from a backup" on the new one. Photos are not included.

## Home Screen icons

`icons/` holds one icon per theme. The page offers iPhone the icon for the theme in use, so pick the theme before Add to Home Screen. `scripts/publish.sh` adds the icon tags to every new build.
