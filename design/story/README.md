# The homepage story (design sources)

The homepage (`app/page.jsx`) is generated from these scripts. Edit here, then regenerate;
don't hand-edit the generated files.

Generated files:

- `components/home/storyMarkup.js`: the desktop and phone markup (server-rendered strings)
- `components/home/desktopStory.js`, `components/home/mobileStory.js`: the scroll animations
- `app/home.css`, `app/fonts.css`: styles, scoped under `.home-d` (desktop) and `.home-m` (phone)
- `public/home/*.svg`: desktop background art, loaded only on large screens; `public/home/plate.svg`
- `public/fonts/*.woff2`: self-hosted fonts

Scripts:

- `gen.py`: drawing helpers (Cajal-style neurons, book covers, the crown mark)
- `build_desktop.py` + `tail.js`: the pinned desktop story (round 4) and its pricing and footer section
- `build_phone.py` + `pieces.json`: the phone story (round 5); `pieces.json` holds the desk still life
- `build_site.py`: turns both into the files above

Regenerate:

```
pip install Hershey-Fonts playwright
python design/story/build_site.py
```

`build_site.py` uses Chrome (set `CHROME=/path/to/chrome` if it is not at `/usr/bin/google-chrome`) to store
the markup exactly as a browser serializes it, which keeps React's hydration check quiet.
