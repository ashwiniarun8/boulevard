# boulevard · website

This is a static HTML, CSS and JavaScript site. The original GSAP opening, local audio, typefaces, two-sided cards, keyboard controls and About section run without a backend. The cards lead to chapter summaries, full illustrated reports, PDF copies, research notebooks and standalone source ZIPs. The numerical results are fixed research snapshots. There is no live model fitting or access to patient records.

## Build from the repository root

Use Node and npm (development environment v26.15.1 and 11.21.3) and Python 3.10+ for the standard-library packager. No METABRIC input or scientific packages are required for this build. In a new checkout install the locked packages first.

```sh
npm --prefix portfolio ci
npm --prefix portfolio run build
python3 -m http.server 8080 --bind 127.0.0.1 --directory portfolio/dist
```

If dependencies are already installed, start with the build command. Open http://127.0.0.1:8080/ and stop the server with Ctrl+C. Use only the generated dist directory as the server root. The repository contains private data locally.

- index.html holds the approved composition and CSS. motion.js drives the intro, cards and links. boulevard.mp3 is the optional intro audio. boulevard.wav is the local master.
- package_submissions.py checks or creates the reviewed archives under submissions/v2. Existing archives with different contents stop the build. For a changed release choose a new version directory in the packager and build script, preserving earlier packages.
- build.mjs copies the required font files and licence notices, GSAP runtime, audio and reviewed documents. It rewrites only the built paths. Use a fresh build directory for releases since unrelated files already in dist are not removed.
- check.mjs uses installed Chrome. Run `CHECK_BUILD=1 npm --prefix portfolio test` after building to verify the published layout and local resource targets at three widths. Without CHECK_BUILD it checks the development tree.

## Publishing

Upload the contents of portfolio/dist to a static host, preserving paths, or run the build above with the repository root as working directory and portfolio/dist as the output. No secrets, API or server runtime are required. Hosting only portfolio/index.html will break the relative paths.

After both GitHub project URLs are readable without authentication, run `SOURCE_PUBLIC=1 npm --prefix portfolio run build` to expose those source links. Until then visitors get source ZIPs. GitHub in the navigation opens the author profile. Email remains inactive pending an address. See the [release checklist](../docs/SUBMISSION.md).
