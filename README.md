# Ravensbrew Coffee Roastery

A responsive, four-page website for a fictional specialty coffee roastery, created as a frontend development final project.

## Overview

Ravensbrew demonstrates semantic HTML, reusable SCSS architecture, Bootstrap components and small JavaScript interactions in a cohesive brand concept.

| Page | Features |
| --- | --- |
| [Home](index.html) | Hero, roast profiles, product highlights and testimonials |
| [About](about.html) | Brand story, timeline, values and team |
| [Products](services.html) | Roast-level filtering, six products and FAQ accordion |
| [Contact](contact.html) | Contact layout, map and locally validated demonstration form |

This is a static portfolio project, not a commercial store. No orders or contact messages are processed.

## Stack

HTML5 · CSS3 · SCSS · Bootstrap 5 · Vanilla JavaScript

SCSS is organized into variables, mixins, shared styles and page-specific partials. JavaScript is separated into small scripts for product filtering and form validation.

## Run locally

```sh
git clone https://github.com/MRamiko/Ravensbrew.git
cd Ravensbrew
python -m http.server 8000
```

Open http://localhost:8000 in a browser. The compiled CSS is included, so no build is needed to view the site. Bootstrap is loaded from a CDN and requires internet access.

To rebuild styles with Dart Sass:

```sh
npm install
npm run build:css
```

## Project layout

```
index.html      Home
about.html      About
services.html   Products and FAQ
contact.html    Contact demo
scss/           Source styles and reusable partials
css/            Compiled stylesheet
js/             Interactive behavior
images/         Local visual assets
```

## Browser smoke tests

The browser workflow checks all four local pages, roast filtering, and contact validation in desktop and mobile viewports. External services are blocked during this smoke test; it does not verify Bootstrap CDN features or the map.

```sh
python -m pip install playwright==1.51.0
python -m playwright install chromium
python tests/browser_smoke.py
```

## Manual checks

- Filter the product grid by Light, Medium and Dark; All restores all six products.
- Navigate filter buttons with the keyboard and inspect the selected state.
- Submit an empty or invalid contact form; browser validation should prevent submission.
- Submit valid demo input; a notice should confirm that no data was sent.
- Inspect all four pages at mobile and desktop viewport sizes.

## Author

Amiran Oniani · [GitHub](https://github.com/MRamiko) · [LinkedIn](https://www.linkedin.com/in/amiran-oniani/)
