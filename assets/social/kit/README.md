# Weekly video maker
1. `git clone --depth 1 https://github.com/sheenika1/godsaccess-world` (photos and songs)
2. In this folder: `npm i @fontsource/playfair-display @fontsource/great-vibes @fontsource/poppins` and `pip install opencv-python-headless playwright numpy`
3. `GAW=path/to/godsaccess-world python3 make_videos.py week.json outfolder`

Each video in week.json: name, photo in assets/, crop 0-1 (0.5 = center), song file name without .mp3, then scenes of [html, seconds].
Photos: selfie.jpg, patio.jpg, yacht1.jpg, yacht3.jpg, boutique.jpg, truck.jpg (crop 0.78), cover.jpg.
Songs: respect-her-worth, gods-standards, love-me-some-me, mirror, ultimate-glow-up, self-love, authority, revenge, limits-on-god.
Text classes: h = hook, m = line, s = pink script name (one short line), k = small gold line, p r / p g = red or green pill, y = gold button, x = crossed-off line, n with i = numbered line.
END:headline|button = closing card with the Arcade logo.
Keep each video 11 to 15 seconds and each line under about 45 characters.
