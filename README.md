# Walk through RMS Titanic

Start at the foot of the Grand Staircase. Look up through the glass dome, ride a lift down to the reception room, or take the stewards’ stairs back up to the Boat Deck. The ship runs in a browser.

![The forward Grand Staircase from A Deck, with the clock above the half-landing](docs/staircase.jpg)

## Run it locally

Use Node.js 24, npm, Python 3.12 or newer, Git and curl. These commands work in a macOS or Linux shell. Use a browser with WebGL 2 and hardware acceleration enabled.

```sh
git clone https://github.com/mike1360/titanic-walkthrough.git
cd titanic-walkthrough
./assets.sh pull
npm --prefix web ci
npm --prefix web run dev
```

Open [localhost:5391](http://localhost:5391/). The first visit takes a little longer while the browser loads the staircase.

The installer downloads about 715 MB in 16 archives from the [model release](https://github.com/mike1360/titanic-walkthrough/releases/tag/assets). It checks each archive against [assets.json](assets.json) before unpacking it into `web/public`. Allow 3 GB of disk space if you plan to build a second copy. You can run the walkthrough without Blender or a GitHub account.

## Where to start

- **Old photographs** lets you stand where the photographer stood. At the Grand Staircase, slide between the model and William H. Rau’s 1911 photograph of *Olympic*.
- Use **Ship map** to search ten decks by room, cabin number or passenger. The [room directory](http://localhost:5391/directory/index.html) also lists passageways, machinery and structural features. Its 2,436 entries include multiple levels of the same space.
- [Start beside the stewards’ stairs](http://localhost:5391/?visit#deckA2/26) on A Deck. Walk straight ahead to reach the Boat Deck. Turn around to walk back down.
- On the bridge, try **Steer the ship**. **The iceberg** lets you watch the reconstructed maneuver or take the helm.

![The four funnels and the port side of the ship underway in daylight](docs/ship.jpg)

| Control | What it does |
| --- | --- |
| Drag | Look around |
| Click the floor | Walk to that spot |
| WASD or arrow keys | Walk |
| Shift / Space | Hurry / jump or climb |
| H | Show or hide history markers |
| L | Switch the staircase lamps |
| P | Open the camera |

Choose **Controls** to adjust the mouse or trackpad.

## What the evidence supports

The model draws on deck plans, contemporary accounts, inquiry testimony and photographs. Surviving photographs of *Olympic* help fill gaps. The history cards distinguish documented details from evidence based on the sister ship, likely arrangements and guesses. One example is the stewards’ staircase. The records support a flight to the Boat Deck. The shape of the guardrails at the top is an interpretation.

Read [How she was built](http://localhost:5391/making/index.html) with the server running, or browse the [source log](research/SOURCES.md), [differences between the ships](research/TITANIC-DIFFERENCES.md) and [reconstruction assumptions](research/GUESSES.md). The [illustrated plan review](http://localhost:5391/directory/review.html) covers nine places where the plans needed interpretation.

## Test and build

After setup, run `npm --prefix web test` for the automated tests and model checks. GitHub Actions runs them and builds the site on pushes and pull requests.

For the full browser walkthrough, install Google Chrome and run the following from the repository root. The tests use Chrome on macOS by default. Set `CHROME` to the Chrome executable on other systems.

```sh
npm --prefix tools/t ci
npm --prefix web run test:ship
```

This also runs the automated tests, checks movement between decks and renders the room groups in Chrome. Allow several minutes.

Run `npm --prefix web run build` to create the static site in `web/dist`. Serve it at the root of a web server. Opening the HTML file directly will not load the models.

## Working on the model

The Three.js application is in [web/src](web/src). The [Blender scripts](blender) show how the rooms were modeled and lit. Some authoring scripts refer to local reference material, intermediate bakes and a working directory called `web_next`. The public release includes the finished models needed to run the game. It omits the private reference collection and intermediate files.

If a stair or doorway looks wrong, include the deck, the direction you were walking and a screenshot in an [issue](https://github.com/mike1360/titanic-walkthrough/issues). For historical corrections, include the source and page or plate number if you have it.

## License

The original code is available under the [MIT License](LICENSE). See [credits and reuse terms](THIRD_PARTY.md) for photographs, passenger data, fonts and model files.
