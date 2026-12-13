# 24 CSS Projects

[Explore the live gallery](https://ivantang26.github.io/24-CSS-Project/) · [Watch the tutorial](https://youtu.be/TzuWIHGFKCQ)

This collection has 25 standalone demos. Pick one in the gallery, try it in the preview, then follow **HTML** or **CSS** to see how it works. **Open demo** gives you a full page you can bookmark or share.

| Start with | Try this | Source |
| --- | --- | --- |
| [Archery target](https://ivantang26.github.io/24-CSS-Project/ArcheryTarget.html) | Resize a ring and see how flexbox keeps its children centred. | [CSS](ArcheryTarget.css) |
| [Adjustable progress bar](https://ivantang26.github.io/24-CSS-Project/AdjustableProgressBar.html) | Pick a percentage with the arrow keys. Watch how `:has()` changes the fill. | [CSS](AdjustableProgressBar.css) |
| [Flashcard](https://ivantang26.github.io/24-CSS-Project/JeopardyFlashcard.html) | Flip between two faces that share one grid cell. | [CSS](JeopardyFlashcard.css) |
| [Contributions graph](https://ivantang26.github.io/24-CSS-Project/GithubContributionsGraph.html) | Reload to draw a new year of simulated activity. | [CSS](GithubContributionsGraph.css) · [JavaScript](GithubContributionsGraph.js) |
| [Word carousel](https://ivantang26.github.io/24-CSS-Project/WordCarousel.html) | Compare the keyframes with the reduced-motion version. | [CSS](WordCarousel.css) |

## Run locally

Download or clone this repository and open [index.html](index.html) in a browser. Each example also opens directly from its own HTML file. Keep the stylesheets, scripts and photos beside the HTML files. Some examples request Google Fonts and fall back to system fonts offline.

## Check a change

Run `python3 _checks/check_gallery.py` from the repository root. This checks local filenames, image descriptions, page titles, viewports and the gallery’s source links. The same check runs on pull requests.

When adding a demo, put its HTML and CSS in the root directory and add a link to the appropriate group in [index.html](index.html). Set `data-css` to the stylesheet filename, `data-tip` to a short explanation and `data-js` only if the demo loads a script. Update the visible count and list numbering, then try the preview on a narrow screen.

## Video walkthrough

[![Watch Ivan Tang’s CSS project tutorial](https://img.youtube.com/vi/TzuWIHGFKCQ/maxresdefault.jpg)](https://youtu.be/TzuWIHGFKCQ)

[Support my work on Patreon](https://www.patreon.com/IvanTang26)
