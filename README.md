# Red Summit

A browser off-road 4x4 game: start in River Village, haul loads through forest, swamp and canyon, and climb to the summit. Made for a phone held sideways; keyboard works on a computer.

[Play Red Summit](https://procontentagency1.github.io/Red-Summit/) in landscape mode. Saves stay in the player's browser.

While driving, open the menu and enable **Show FPS** to check the game version. **River test** compares terrain options during a controlled crossing. Flat ford and Flat regular temporarily simplify the colour of different terrain groups. The 10 m patch near the jeep and the water surface keep their normal materials. These options only run during the test. Let the test drive, then tap **Copy results**. **Speed test** covers the wider route. **Terrain test** compares the patch shader and grid cache.

## Developing

Edit the root `index.html` directly. There is no build step. Read [project rules](CLAUDE.md), [current status and release checks](HANDOFF.md), [performance plan](IDEAS.md#urutan-optimasi-selanjutnya) and [test instructions](tools/README.md) in Indonesian. Pushing to `main` publishes to GitHub Pages.

## Credits

- Textures, plants and sky: [Poly Haven](https://polyhaven.com) and [ambientCG](https://ambientcg.com), CC0
- Sounds: [LaSonothèque](https://bigsoundbank.com) and [OpenGameArt](https://opengameart.org), CC0 recordings
- Libraries, loaded from jsDelivr: [three.js](https://threejs.org) (MIT), [Rapier](https://rapier.rs) (Apache-2.0)
