# Adroit Site

The landing page and the user documentation for [Adroit](https://github.com/adroit-app/Adroit), published at [adroit.lambdalisue.com](https://adroit.lambdalisue.com).

## Tech stack

- [Astro](https://astro.build) with [Starlight](https://starlight.astro.build) for the documentation: sidebar, full-text search (Pagefind), light and dark themes and the table of contents come with it.
- The landing page (`src/pages/index.astro`) is a plain Astro page with its own styles, outside Starlight. It follows the theme chosen in the documentation, or the system's.
- Instrument Sans for the text and JetBrains Mono for code and keys, self-hosted through Fontsource.
- Colours and logos follow [adroit-brand](https://github.com/adroit-app/adroit-brand): vermilion, ink and white, with the current pane of the mark in white where the ground is vermilion.
- Deployed to GitHub Pages by `.github/workflows/deploy.yml` on every push to `main`. The custom domain is set in the repository's Pages settings; a `CNAME` file would have no effect with this kind of deployment.

## Development

With Nix, `nix develop` gives Node.js, just and Python. Without it, Node.js 24 and Python 3 are enough.

```sh
just install   # npm install
just dev       # dev server with hot reload
just check     # type check, build, link check
just preview   # serve dist/
```

## Layout

```
src/
├── pages/index.astro          # landing page
├── components/
│   ├── Shot.astro             # a screenshot, in the page's theme
│   ├── PanesMark.astro        # the mark whose current pane h, j, k and l move
│   ├── Command.astro          # a command with a button that copies it
│   ├── Analytics.astro        # the Google Tag Manager tag, in production builds only
│   └── Head.astro             # Starlight's head with that tag added
├── content/docs/docs/         # the documentation, served under /docs/
├── assets/logo/               # the logo, from adroit-brand
├── assets/screenshots/        # <name>-light.png and <name>-dark.png
└── styles/                    # fonts, landing page, Starlight theme
public/                        # favicon, touch icon, social preview
scripts/
├── check-links.py             # checks every internal link and #fragment in dist/
├── social.html                # the source of public/social.png
└── screenshots/               # makes the screenshots
```

When a page of the documentation moves or goes away, add its old address to `redirects` in `astro.config.mjs`.

## Keeping up with Adroit

The documentation describes the latest release of Adroit, not its `main` branch, in the words of a user. Its source of truth is `docs/spec/` in the Adroit repository at the release's tag. Describe only what the specs promise, and when the behaviour changes there, change the page that describes it here. The complete key and settings references are generated in the Adroit repository; link to them rather than copying them.

## Screenshots

The screenshots are of the released app, in a throwaway macOS VM. The repositories and conversations in them are made up: `demo-agent.py` stands in for the agents and plays `scenarios.json`. Never take them on a machine in use, and look at each one at full size before adding it.

Copy `scripts/screenshots/` and the release's disk image into the guest and run there:

```sh
./setup.sh              # the demo agents and repositories; replaces ~/src
./install.sh Adroit.dmg # the app and its server
./start.sh              # the demo sessions
./reset.sh              # ends them, to play them afresh
```

With the screen at 2880x1800 pixels and Adroit's window zoomed, take a picture of the whole screen for each name `crop.mjs` lists, in both appearances. Then cut them on the host:

```sh
node scripts/screenshots/crop.mjs <folder of pictures>
```

`public/social.png` is `scripts/social.html` pictured at 1200x630.

## Writing the documentation

- Write in English, in plain words: short sentences, the names of menus and settings as the app shows them, in bold.
- Write keys as `<kbd>` elements, as they are on macOS (`Cmd`). The Keys page says what stands for them on Linux.
- Link between pages with absolute paths (`/docs/window/`). `just check` fails on a link to a page or a heading that does not exist.
