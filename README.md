# HansKari Gamoz — Developer Website

A static, dependency-free website for the HansKari Gamoz Google Play developer
account. Built with plain HTML, CSS, and JavaScript — no build step, no
backend, no paid frameworks.

```
/index.html              Home page
/privacy-policy.html     Privacy policy page
/assets/css/style.css    All styling (design tokens at the top of the file)
/assets/js/main.js       Mobile menu, scroll header state, scroll-reveal animation
/assets/img/             Optimized artwork, favicons, and social share image
```

## 1. Before you publish — required customization

This site was written to follow Google Play's developer policy guidance (no
claims of affiliation with Google, no superlative/ranking claims, no fake
testimonials or stats). It still needs a few things from you before it should
go live:

### Domain / URL
- Production URL: `https://hanskari-gamoz.github.io/`.
- Canonical URLs, Open Graph URLs, `robots.txt`, and `sitemap.xml` are already
  configured for this domain.

### Social share image
- `assets/img/og-image-v2.jpg` is the finished **1200×630** social card. Once
  the domain is known, make the `og:image` and `twitter:image` values absolute
  URLs so link-preview crawlers can retrieve it reliably.

### Favicon / brand mark
- `assets/img/favicon.png` and the inline compass icon used in the nav/footer
  are a generic placeholder mark, not a real logo. Swap in your own brand mark
  if you have one.

### Games section
- The three game cards are "Survival Monsters Gun Imposter," "Island Explorer,"
  and "Mystery Path." The first is the active in-development game; the other two
  are presented as future concepts, not released products. Update each one as games are ready:
  1. Replace the `<h3>` title and description paragraph.
  2. Swap the inline SVG icon if you'd like something more specific to the game.
  3. Once the game is published, replace the disabled "Game page coming soon"
     button with a real link, for example:
     ```html
     <a class="btn btn-primary" href="https://play.google.com/store/apps/details?id=YOUR_PACKAGE_NAME">
       View on Google Play
     </a>
     ```
  4. Remove the "Coming soon" badge once the game is live.
  5. To add a fourth (or more) game, copy an existing `<article class="game-card reveal">`
     block in `index.html` and edit it — the grid layout adjusts automatically.

  **Do not** present a game as published, or link to a store listing, unless
  it is actually live — this matters both for honesty with players and for
  Google Play policy compliance.

### Privacy policy
The privacy policy now describes the expected Google/Unity advertising,
measurement, diagnostics, device-information, consent, support, deletion, and
under-13 practices for the current release plan. Before each game release,
confirm that its final SDK list and Google Play Data safety form match the
policy, and remove any provider that is not included in that release build.

If you publish more than one game with meaningfully different data practices,
consider maintaining a separate privacy policy per game (e.g.
`privacy-policy-game-name.html`), or clearly separating each game's specifics
within this page.

### Contact email
The contact email (`HansKari.Gamoz@outlook.com`) is already wired up as a
`mailto:` link in the nav, hero, contact section, and footer of both pages.
Update it everywhere (a simple find-and-replace across the HTML files) if it
ever changes.

## 2. Running locally

No build tools or installs are required. Any of the following work:

- Open `index.html` directly in a browser, **or**
- Run a simple local server from the project root so relative paths and the
  Open Graph tags behave the same way they will in production:
  ```bash
  python3 -m http.server 8080
  # then visit http://localhost:8080
  ```

## 3. Deploying

This is a plain static site, so any static host works. A few options:

### GitHub Pages
1. Push this folder to a GitHub repository.
2. In the repository, go to **Settings → Pages**.
3. Under "Build and deployment," choose **Deploy from a branch**, select your
   main branch and the root (`/`) folder.
4. Your site will be published at `https://<username>.github.io/<repo>/`.

### Netlify
1. Drag and drop this folder onto the Netlify dashboard ("Deploys" tab), or
   connect the repository via "Add new site → Import an existing project."
2. No build command is needed — leave the build command blank and set the
   publish directory to the project root.

### Vercel
1. Import the repository in the Vercel dashboard.
2. Framework preset: choose **Other** (no build step required).
3. Leave the output directory as the project root.

## 4. Notes on what's intentionally *not* included

To keep the site simple, fast, and policy-safe, this build deliberately avoids:

- Any backend, database, or server-side code.
- Forms that submit anywhere — the only contact method is a `mailto:` link.
- Cookies or tracking/analytics scripts of any kind.
- Superlative or ranking claims ("best," "#1," "award-winning," etc.) and any
  claim of affiliation with Google, Google Play, or Android.
- Fake testimonials, ratings, awards, or download counts.

If you later add real games with real store links, real screenshots, or a
real studio logo, the structure above is built to make those swaps simple
without needing to touch the CSS or JS.

## 5. Privacy and external requests

The published pages use system fonts and make no external font, analytics,
tracking, or advertising requests. The only outbound action is a visitor
choosing to open the contact email link.

If third-party scripts or embeds are added later, update both the privacy
policy and the deployment Content Security Policy in `_headers`.
