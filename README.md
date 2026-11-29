# ECLIPSE

A Pygame platform game that uses Tiled maps loaded with PyTMX. The browser
version is packaged with Pygbag and published through GitHub Pages.

Q: Is the game complete?
Ans: I am afraid not, It is far from being finsihed. But I will be working on this next week as well so it should be interesting looking forward.

## DEMO: https://zeta-samuel.github.io/dark-fantasy/

Note: I am not so satisfied with this week's work but it probabaly falls 'under bare minimum working code' so could be worse.

## Inspiration
The ideas came up as I went through the making of the game. The word fantasy, I knew smt Hollow Knight related would be great but with a twist.

Even though the game is in early testing phase, I hope you enjoy it!

If you are a big fan of Hollow Knight then this game will most likely grab your attention. I will be finsihing this game on week 7 of terra and add plenty of unique mechanics. As a Hollow Knight SilkSong player myself, the project has followed the theme pretty neatly.

## Proof:

![Player Standing](proof/stand.png)
![Player Flying](proof/fly.png)

## Run on desktop

```sh
python -m pip install -r requirements.txt
python main.py
```

## Run in a browser locally

```sh
python -m pip install -r requirements.txt
python -m pygbag .
```

Open [http://localhost:8000](http://localhost:8000) after the local server
starts. The first browser launch may take a little while to load the runtime.

## Publish with GitHub Pages

Push to the `main` branch and the workflow in `.github/workflows/pages.yml`
will build and deploy the game. The workflow configures GitHub Pages for
Actions deployment, and the resulting Pages URL will be shown in the workflow.

PyTMX 3.32 is included in the repository under `pytmx/` because Pygbag's
browser package catalog does not provide it. Its LGPL license is included in
`PyTMX-3.32.dist-info/`.

## Controls

- **A / D**: move
- **Space**: jump
- **Q**: switch between walking and flying
- **W / S**: fly up / down while flying
- **Escape**: quit

## Un-implemented Ideas

- The flying ability is broken so a 3 second timer
- You can move up and down in the walking mode
- Climbing up or falling down using certain keys
- Proper animation detection
