# Credits and reuse

The [MIT License](LICENSE) covers Mike Murray’s original software and its accompanying documentation, including the scripts that generate the ship. Historical sources, third-party data, fonts and dependencies retain their own terms. The model archives are supplied for use with the walkthrough. No separate license for redistribution of the compiled artwork is granted here.

## Photographs

The [photo register](PHOTOS.md) identifies the included pictures. Some were resized or cropped for the site. The [research catalogue](research/making/SOURCES-TABLE.md) also cites works consulted for facts, dimensions and historical context. A citation does not imply that the picture is included or licensed for reuse.

## Passenger data

[everyone.json](web/src/everyone.json) adapts [Passengers of the Titanic](https://en.wikipedia.org/wiki/Passengers_of_the_Titanic) by [Wikipedia contributors](https://en.wikipedia.org/w/index.php?title=Passengers_of_the_Titanic&action=history), accessed December 25, 2026. That adaptation is available under [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Names and titles were normalized, selected records corrected and people already listed with cabins removed. See [the conversion script](research/everyone.py) and [passenger research](research/PASSENGERS.md).

## Fonts and libraries

- [Libre Franklin](docs/Libre-Franklin-LICENSE.txt) and [Goudy Bookletter 1911](docs/Goudy-LICENSE.txt) are distributed under the SIL Open Font License 1.1. The copies in the making-of page come from Fontsource.
- The viewer uses [Three.js](https://github.com/mrdoob/three.js/blob/dev/LICENSE) and [three-mesh-bvh](https://github.com/gkjohnson/three-mesh-bvh/blob/master/LICENSE). The [application lockfile](web/package-lock.json) and [test lockfile](tools/t/package-lock.json) record the dependency versions and package licenses.
