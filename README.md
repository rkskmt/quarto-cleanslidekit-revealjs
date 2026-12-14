# CleanSlideKit RevealJS

[![Open the live sample course in your browser](doc/gif/index-nav.gif)](https://rkskmt.github.io/quarto-cleanslidekit-revealjs/)

**A Quarto reveal.js theme for building lecture & class materials.** It pairs a
clean slide design with a complete, batteries-included classroom UI — installed
with one `quarto add`, zero configuration, no build step.

<p align="center"><a href="https://rkskmt.github.io/quarto-cleanslidekit-revealjs/"><ins><b>▶ Try the live demo →</b></ins></a></p>

> The full sample course, running in your browser — a real reveal.js deck, not
> a video. Press <kbd>t</kbd> for the slide list, <kbd>Ctrl</kbd>+<kbd>F</kbd> to
> search across every lecture, and click a code block's **⤢** to zoom.

[![version](https://img.shields.io/badge/dynamic/yaml?url=https%3A%2F%2Fraw.githubusercontent.com%2Frkskmt%2Fquarto-cleanslidekit-revealjs%2Fmain%2F_extensions%2Fcleanslidekit%2F_extension.yml&query=%24.version&label=version&color=blue)](_extensions/cleanslidekit/_extension.yml)
![quarto](https://img.shields.io/badge/quarto-%E2%89%A5%201.4-75AADB)
![license](https://img.shields.io/badge/license-MIT-green)

The theme is derived from [`clean`](https://github.com/grantmcdermott/quarto-revealjs-clean)
by Grant McDermott; everything else (the UI kit, Lua filters, JP typography)
is added on top.

## Quick start

```bash
quarto add rkskmt/quarto-cleanslidekit-revealjs
```

```yaml
---
title: "My lecture"
format: cleanslidekit-revealjs
---
```

That's it — no paths to wire up, nothing to `include-in-header`. The CSS and
all six UI modules ship with the extension and are copied next to your
rendered deck automatically. For a live tour, render [`example.qmd`](example.qmd)
(single deck) or the [`sample/`](sample/) course site — the GIFs below are
recorded from the latter.

## Highlights

- 🧭 **Course-site navigation** — footer prev/next + slide counter, a Home
  button on every deck, and index ↔ deck round-tripping that remembers where
  you were.
- 📋 **Slide-list drawer** — <kbd>t</kbd> opens an instant list of every
  slide title; jump anywhere in a 40-slide deck in two keystrokes.
- 🔍 **Site-wide search** — full-text search across *all* decks of the
  course, available from any slide.
- 🫣 **Slide peek** — link to one slide of *another* deck; it opens in a
  modal, fully rendered, without navigating away.
- 💻 **Code that teaches** — copy buttons, a full-screen code zoom with
  pan & font-size control, dashed "Result" frames, code-fold answers styled
  as buttons.
- 🏵️ **Rosette badges** — mark slides *important / practice / FYI* with one
  class; badges also show as colored dots in the slide list.
- ✍️ **Authoring shorthands** — Lua filters for `==highlights==`,
  image + citation slides, figure scaling, Plotly embeds, and more.
- 🗂️ **Course index pages** — an auto-numbered, color-coded card grid for
  your lecture list, plus a matching handouts page.
- 📄 **Real-PDF handouts** — an author-side tool that prints decks to
  vector, selectable-text PDFs (handout or one-per-slide mode).
- 🇯🇵 **Japanese-first, English-ready** — `lang: ja` defaults, an `.en` style
  for English co-notation; all UI strings switch
  between Japanese and English with the document `lang`.

---

## The UI kit

Six small vanilla-JS modules (no framework, no build step) load on every
deck. Everything degrades gracefully — remove a file and the rest keeps
working.

### Navigation chrome (`slide-ui.js`)

A prev/next + `n / N` counter sits in the bottom-right corner (clear of the
left-aligned body text on long scrolled slides), and a Home button in the
same corner returns to `index.html`. The whole course behaves like one
site: after Home, pressing **→ on the index** returns you to the exact
slide you left (remembered per tab). Going back from a deck's first slide
does not leave the deck; only Home does. Touch-safe on tablets — ghost clicks and double-fired
gestures are coalesced into single steps.

The same module quietly fixes classroom papercuts: an opened code-fold that
would expand off-screen is scrolled into view, data-URI images (e.g. d2's
inline SVGs) open correctly in the lightbox, and the selected tab of any
tabset is **remembered per page** across visits.

![Course-site navigation: index → deck → Home → resume where you left](doc/gif/index-nav.gif)

### Slide-list drawer (`toc-ui.js`)

<kbd>t</kbd> or <kbd>Ctrl+L</kbd> (or the list button, bottom-right) opens a
side drawer listing every slide title — built straight from the DOM, no
thumbnail rendering, so it opens instantly even on long decks.
<kbd>↑</kbd><kbd>↓</kbd> + <kbd>Enter</kbd> to jump, <kbd>Esc</kbd> to close.
Break slides render as section dividers, badge slides get a colored dot, and
the current slide is highlighted and scrolled into view. A formula in a title
shows as MathJax draws it on the slide, typeface included (`\mathcal{N}`,
`\mathbb{w}`).

![Slide-list drawer: t to open, arrows + Enter to jump](doc/gif/toc-drawer.gif)

### Site-wide search (`search-ui.js`)

A search button on every deck (or <kbd>Ctrl+F</kbd> / <kbd>/</kbd>) opens a
modal that searches the **entire course** via Quarto's generated
`search.json` — students can find "overfitting" across all lectures without
knowing which deck it was in. An inline `#search-input` / `#search-results`
pair on the index page is wired up automatically if present.

![Site-wide search: find a term across every deck of the course](doc/gif/search.gif)

When single decks are rendered, Quarto never removes the search entries of
slides that were renamed or deleted, so dead hits pile up. Register the kit's
cleanup script (Python, standard library only) in your `_quarto.yml`, and every
render leaves only the entries of slides that exist:

```yaml
project:
  type: website
  post-render: _extensions/rkskmt/cleanslidekit/prune-search-index.py
```

### Slide peek (`peek-ui.js`)

```markdown
[Last week's recap](other-deck.qmd#slide-id){.peek}
```

opens **that slide** from another deck in a modal overlay. The target
deck really loads (in an iframe), so MathJax, Plotly and code highlighting
render exactly as in the original. When one slide is not enough context,
students can page through that deck inside the peek (‹ › and the arrow
keys, or the slide list with <kbd>t</kbd>); a **Back to linked slide**
button in the header takes them back. Nothing in the peek leads out of that
deck: Home, search and links to other pages are disabled. Closing it
(<kbd>Esc</kbd> / backdrop / ×) always lands them right back where they
were, so nobody wanders off into another deck mid-lecture. Give the target
slide an explicit id: `## Heading {#slide-id}`.

![Slide peek: a slide from another deck in a modal; → pages that deck, the back button returns to the linked slide](doc/gif/peek.gif)

### Code zoom (`slide-ui.js`)

Every multi-line code block gets copy and expand buttons. Expand opens a
full-screen modal: <kbd>Ctrl</kbd>+wheel adjusts font size, hold
<kbd>Space</kbd> and drag to pan, one click copies, <kbd>Esc</kbd> closes.
Perfect for "can you see the back row?" moments.

![Code zoom: full-screen modal with font-size control and copy](doc/gif/code-zoom.gif)

### Rosette badges (`badge-ui.js`)

```markdown
## Important slide {.badge-important}
## Exercise {.badge-practice-ja}
## FYI {.badge-fyi .badge-important}   <!-- badges stack side by side -->
```

Puts a scalloped rosette badge at the title's right shoulder — SVG generated
client-side, pinned to the slide (it never drifts on tall screens). Presets:
`important` / `practice` / `fyi`, each with a `-ja` variant that puts the
Japanese word in the center.

---

## Authoring shorthands (Lua filters)

Nine self-contained filters, active out of the box:

| Write | Get | Filter |
|---|---|---|
| `==backpropagation==`, `==multi word too==` | inline highlight (white-on-blue marker); phrases may span spaces, a literal `a == b` stays untouched | `hl.lua` |
| `## **Tweak** Heading` | the bolded word becomes a label chip in the title (works with any word) | — (CSS) |
| `過学習（[overfitting]{.en}）` | English co-notation typography; bold inside for spell-outs: `DNN（[**Deep Neural Network**]{.en}）` | — (CSS) |
| `::: {.fig-cite src="img.png" height="400px"}` + nested `::: {.cite}` | sized image with a source-citation line | `cite-image.lua` |
| `## {.bg-cover src="img.png"}` | full-bleed background-image slide (+ `.cite` for the credit) | `cite-image.lua` |
| `::: {.fig width="50%"}` around a code cell | scales the *computed* figure — revealjs normally drops `out-width` for these | `figscale.lua` |
| `::: {.plotly-iframe src="fig.html" width="900" height="520"}` | a Plotly HTML export embedded as a sized iframe | `plotly-iframe.lua` |
| `::: {.takeaway title="In short"}` | a small title tag on the key-message box's top-left shoulder — see `.takeaway` under [Slide components](#slide-components-css) | `takeaway.lua` |
| `::: {.mini-slide width="60%" label="Sample"}` | a slide drawn inside a slide; its text scales with the frame — see [Mini slide](#mini-slide) | `mini-slide.lua` |
| `::: {.table-style first-col-rule="3px" col-rules="all" head-align="center"}` around a table | per-table rules and header alignment — see [Tables](#tables) | `table-style.lua` |

Two more filters work behind the scenes: `slide-body.lua` wraps slide content
for the layout CSS, and `card-grid.lua` hardens the lecture-index grid
against a Pandoc section-hoisting edge case that would otherwise break
navigation.

## Slide components (CSS)

`custom.css` ships a set of ready-made classroom components — plain Pandoc
classes, no inline styles:

- **`.tweak`** — hands-on "change one line & see what happens" practice
  blocks. A two-column table (intent | code) or a bullet list renders as
  auto-numbered row-bands with a coral accent:

  ```markdown
  ::: {.tweak}
  | Goal | Code |
  |--|--|
  | Train longer | `range(1, 4)` → `range(1, 9)` |
  | Widen the hidden layer | `128` → `512` |
  :::
  ```

- **`.prompt`** — a neutral rounded frame that marks "this paragraph is the
  exercise statement".
- **`.takeaway`** — a large, centered key-message box for the end of a slide.
  It stays in normal flow, so it never overlaps taller content:

  ```markdown
  ::: {.takeaway}
  One slide, one key message.
  :::
  ```

  The default is a black frame on white. Add `.dark` for white text on a
  black fill:

  ```markdown
  ::: {.takeaway .dark}
  One slide, one key message.
  :::
  ```

  Add `title` for a small tag on the frame's top-left shoulder, like the
  legend of a fieldset (`takeaway.lua`):

  ```markdown
  ::: {.takeaway title="In short"}
  One slide, one key message.
  :::
  ```

  The title is inline markdown, so math, bold and links work. Pandoc reads
  backslash escapes in an attribute value first, so double the backslashes
  in math: `title="$y \\in \\{0, 1\\}$"`.

- **`.caption-note`** — an annotation caption for whatever sits directly
  above it (a table, a figure, a code block). The chip shrinks to its content;
  the body may be a paragraph, several paragraphs, or a list (rendered with
  quiet gray markers). The chip and its lines are centered (a list inside
  stays left-aligned); add `.left` to keep chip and text at the left edge, in
  line with a table or code output above it. Use `.left` for a note of
  several sentences that reads a code block or its output line by line: long
  centered prose is harder to read. `.center`, from decks written before
  1.14.0, is still accepted and changes nothing.
- **`.table-compact`** — a small markdown table keeps its natural width and
  sits centered instead of stretching across the slide (a 2×2 confusion
  matrix, say). Combines with `.table-style` below.
- **`.columns-v-center`** — on the `.columns` div, aligns the columns on their
  vertical centers instead of Quarto's default top edge. For a short figure
  beside a tall block of text; leave it off when both columns are text, where
  top alignment reads better:

  ```markdown
  :::: {.columns .columns-v-center}
  ::: {.column width="70%"}
  Text that sets the row height
  :::
  ::: {.column width="30%"}
  ![](imgs/small.png)
  :::
  ::::
  ```
- **`.break-slide`** + **`.break-title`** — section-divider slides; they
  also appear as dividers in the slide-list drawer. An optional
  **`.break-subtitle`** adds a smaller gray line under the title (the drawer
  lists the title only):

  ```markdown
  ## {background-color="white" .center .break-slide}

  ::: {.break-title}
  Beyond vanilla gradient descent
  :::

  ::: {.break-subtitle}
  Momentum and adaptive step sizes
  :::
  ```
- **Result frames** — code-cell stdout renders in a dashed outline with a
  small "Result" tag, visually distinct from source code.
- **Callouts, restyled** — Quarto callouts get solid colored header bars
  with white text/icons, tuned for slide contrast.
- **Code-fold as button** — `code-fold` summaries ("Show the answer") render as
  an obvious clickable button.
- **Compact tabsets** — Quarto's native `.panel-tabset` restyled as a small
  segmented control, with the selected tab remembered per page.
- **Scroll hint** — the first time a slide taller than the frame is shown,
  a chevron dips twice at the bottom center and fades out, signalling
  there's more below. Scrolling dismisses it; once per slide per visit.

### Mini slide

`.mini-slide` draws a slide inside a slide: a framed page for showing what a
slide should look like — a sample of the slides students hand in, a
before/after of a slide design, a page of a report. Ordinary markdown goes
inside (`mini-slide.lua`):

```markdown
::::: {.mini-slide width="60%" label="Sample"}

::: {.mini-title}
Problem
:::

:::: {.mini-row}

::: {.mini-col}
- **Persona**: a second-year student who commutes by train
- **Pain**: every subject announces its deadlines through a different channel
:::

::: {.mini-fig}
[Math: in class]{.mini-chip}
[English: e-mail]{.mini-chip}
↓
[Missed deadline]{.mini-chip .warn}
:::

::::

::: {.mini-foot}
Presenter: Aoki
:::

:::::
```

The page keeps its aspect ratio and its text scales with the frame, so the
same source reads the same at any width, on screen and in the handout PDF.
Sizes are in points of the page drawn: a page is 540pt high like a PowerPoint
slide, so the default body text is 24pt on that page. Content that does not
fit is clipped, as on a real slide — lower `text` or cut the content.

| Attribute | Sets | Default |
|---|---|---|
| `width` | width of the frame (`60%`, `640px`), centered | fills the enclosing block (a column, say) |
| `ratio` | aspect ratio of the page, `W:H` | `16:9` |
| `text` | body text size in points of the page; the other parts scale with it | `24` |
| `accent` | color of the title rule, the lead band and accent chips | `#2f6fb7` |
| `label` | a tag in the top-right corner (`Sample`, `Before`, …) | none |

| Part | Is |
|---|---|
| `.mini-title` | the title of the page, over a rule in the accent color |
| `.mini-lead` | one key phrase on a tinted band |
| `.mini-row` | blocks side by side: `.mini-col` blocks share the width, a `.mini-fig` takes the width of its figure |
| `.mini-fig` | a centered figure: an image, or a diagram stacked from `[text]{.mini-chip}` spans (`.accent`, `.warn`) and arrow characters |
| `.mini-foot` | the line in the bottom-right corner |
| `.cover` (on the frame) | a title page: centered, large title without the rule |

An image inside takes `height="60%"` or `width="40%"` as a share of the page,
so it scales with the frame too; any other unit stops the render.

### Tables

Every markdown table gets the same clean look: bold first column with a
2px rule on its right, a 2px rule under the header row, no other lines.
To change that for one table, wrap it in `.table-style` and set only what
differs (`table-style.lua`):

```markdown
::: {.table-style first-col-rule="3px" col-rules="all" head-rule="3px" head-align="center"}
| Metric | Meaning | Formula |
|---|---|:---:|
| **Precision** | true among those predicted positive | $\frac{TP}{TP+FP}$ |
| **Recall** | found among those actually positive | $\frac{TP}{TP+FN}$ |
:::
```

| Attribute | Value | Effect |
|---|---|---|
| `first-col-rule` | CSS width or `none` | the rule right of the first column (default 2px) |
| `col-rules` | `all` or `2,3` | which other columns get a vertical rule on their right edge; the last column never does |
| `col-rule` | CSS width | width of those rules (default 1px) |
| `row-rules` | CSS width or `none` | rules between body rows (default none) |
| `head-rule` | CSS width | the rule under the header row (default 2px) |
| `head-align` | `left` / `center` / `right` | aligns the header cells only; body cells keep the column markers (`|:--:|`) |
| `rule-color` | CSS color | every rule of this table (default: the theme's grays — `#aaa` vertical, `#D3D3D3` horizontal) |
| `widths` | `auto` or `auto,auto,45%,auto` | column widths. Pandoc fixes them from the dash counts of the separator row once any line of the table exceeds 72 characters (CJK counts double); `auto` drops that so the browser sizes each column by its content, and a list fixes the listed columns to a share of the table width while the rest stay automatic |

`.table-compact` (natural width, centered) combines with it:
`::: {.table-compact .table-style col-rules="all"}`.

## Lecture index

A card-grid component turns your course's **index page** into numbered,
color-coded lecture cards — no inline CSS, just classes:

````markdown
## My course

[PDF](handouts.qmd){.pdf-gate}          <!-- top-right gate → handouts page -->

:::: {.lectures}

### Getting started {.sec .cat1}
::: {.grid .cat1}
- [Lecture one](lecture-one.qmd)
- [Lecture two](lecture-two.qmd)
:::

### Going deeper {.sec .cat2}
::: {.grid .cat2}
- [Lecture three](lecture-three.qmd)
:::

### Appendix {.sec}
::: {.grid .app}
- [Extra material](extra.qmd)
:::

::::
````

- **Auto-numbered** — `01, 02, …` via a CSS counter (continuous across
  categories, survives reordering — don't put numbers in the link text).
- **Per-category color** — `.cat1`–`.cat5` (blue / green / amber / purple /
  pink); put the same `.catN` on both the `### {.sec}` header and its
  `::: {.grid}`.
- **`.app`** — an un-numbered (`◦`) group for appendix / reference items.
- **Handouts page** — a sibling `handouts.qmd` with the same grid but
  `::: {.grid .catN .dl}` linking PDFs; `.dl` adds a PDF doc icon, and the
  `.pdf-gate` link on the index points to it. (Generate the PDFs with
  [`tools/qmd2pdf`](tools/).) The badge is gated at render time: if `pdf/`
  next to the index holds no PDF (fresh clone, or a course without handouts
  yet), the link is dropped from the output — safe to leave in `index.qmd`.
- **Layouts:** one line in the course's `_metadata.yaml` switches the
  index and the handouts page together, with no change to their markup:
  `lecture-index: cards` (the default), `ruled` or `network`. The ruled and
  network layouts ignore category colours, open in reveal.js's scroll view
  and are laid out at the window's width instead of scaling the 1280×720
  slide. On the handouts page, `.idx-lead` and the backlink take the search
  box's and the gate's places. In every layout, the index page turns off the
  scroll view's snapping, so a long list can stop anywhere.
- **Ruled layout:** heavy black rules and one accent colour. The slide
  title, the search box and the PDF gate become one framed bar, and each
  category becomes a framed box of numbered rows, two columns wide (one
  below 800px). The accent is yellow unless the metadata key `ruled-accent`
  sets another hex colour (`ruled-accent: "#7fd3ff"`); the text on it turns
  black or white, whichever reads better.
- **Network layout:** each numbered category is a layer, a column of round
  nodes fully connected to the next column; `.app` items sit under a dashed
  rule. Add `.output` to the last category's header
  (`### Project {.sec .cat5 .output}`) to draw it as the output layer. Below
  1120px each label moves under its node, and below 720px the layers stack
  in one column. Hovering or keyboard-focusing a
  node fires it: the node, its edges and the nodes of the two neighbouring
  layers light up. Metadata keys tune the look: `network-accent` (nodes),
  `network-active` (hover) and `network-line` (lines) take a hex colour,
  `network-line-width` takes 0.25 to 6 (px) and `network-node-size` takes 24
  to 72 (px).
- **Attention lines:** `network-lines: attention` keeps the network
  layout's columns and nodes but draws causal attention instead: each
  lecture is joined to every lecture before it, by a line as wide and as dark
  as its weight. Hovering a node lights up the earlier lectures as far as
  their weights go, with each weight beside its node. The weights are a
  made-up but stable pattern (a softmax that favours the lecture itself, the
  one just before it and its own category), not computed from the decks.
  `network-lines: full` (the default) keeps the fully connected layers.
- **Term tabs** — split a long index (e.g. two semesters) by wrapping the
  grids in Quarto's native tabset; it renders as a compact segmented control
  and the selected term is remembered when students come back:

  ````markdown
  :::: {.panel-tabset}

  ### First term

  ::: {.lectures}
  …first-term grids…
  :::

  ### Second term

  ::: {.lectures}
  …second-term grids…
  :::

  ::::
  ````

## PDF handouts (`tools/qmd2pdf`)

An author-side tool (not installed by `quarto add`) that prints any deck to a
**real, vector, selectable-text PDF** via headless Chrome:

```bash
tools/qmd2pdf deck.qmd                 # handout: slides stacked as a flowing document
tools/qmd2pdf deck.qmd --mode slides   # classic one-slide-per-page
tools/qmd2pdf deck.html --no-render    # print an already-built .html
```

Handout mode un-reveals the deck — each slide becomes a natural-height block,
paginated by real rendered height, so overflowing slides and full code
listings are kept intact, not clipped. Tabsets are expanded into headed
sections so every tab is included. It also handles lazy-loaded images,
`.fig-cite` photo slides, and even WebGL content (Plotly 3D / maps) via
software rendering. See [`tools/README.md`](tools/README.md).

## Keyboard cheat sheet

| Key | Where | Action |
|---|---|---|
| <kbd>t</kbd> / <kbd>Ctrl+L</kbd> | any slide | open the slide-list drawer |
| <kbd>Ctrl+F</kbd> / <kbd>/</kbd> | any slide | open site-wide search |
| <kbd>↑</kbd><kbd>↓</kbd> + <kbd>Enter</kbd> | drawer | move / jump |
| <kbd>→</kbd> on the index | index | return to the slide you left |
| <kbd>Ctrl</kbd>+wheel | code zoom | adjust font size |
| <kbd>Space</kbd>+drag | code zoom | pan |
| <kbd>Esc</kbd> | any modal | close |

Every modal suspends reveal.js's own keyboard while open — arrow keys never
navigate the deck out from under a dialog, and keys are never hijacked while
you type in an input.

## Defaults you may want to override

- **`lang: ja`** is set by default (these decks are Japanese). Override per
  document with `lang: en` in your front matter — the UI strings (search,
  slide list, peek, code zoom) follow it automatically.
- Geometry is `1280×720`, `margin: 0.06`, `scrollable: true`, `menu: false`,
  `highlight-style: github`. Mermaid ships with tightened node spacing for
  slide real estate.
- The Home button links to `./index.html` — the assumption is a course site
  where decks sit next to an index page.

## Optional add-ons (not bundled)

These are *separate* Quarto extensions, deliberately left out so the format
renders out of the box. Add them yourself if you want their features, then
list them under `filters:` in your own `_quarto.yml` / front matter.

```bash
quarto add quarto-ext/lightbox        # image lightbox; then: lightbox: auto
quarto add data-intuitive/d2          # d2 diagrams (also needs the `d2` binary)
```

## MathJax (math rendering)

Math works out of the box: Quarto's revealjs supplies **MathJax v2.7.9** from a
CDN, so nothing is bundled here. If you need a fully **offline** deck, vendor
MathJax yourself and point at it in your document:

```yaml
format:
  cleanslidekit-revealjs:
    html-math-method:
      method: mathjax
      url: "./libs/mathjax/MathJax.js"
```

(Note: Quarto's reveal math plugin hardcodes the `TeX-AMS_HTML-full` config and
ignores `?config=` query overrides — vendor the matching v2.7.9 build.)

**Double-struck letters.** MathJax v2's own fonts hold double-struck capitals
only, so `\mathbb{w}` would come out as a plain upright w. The theme ships a
6 KB font with the double-struck letters of DejaVu Serif (`double-struck.woff2`,
declared in `custom.css` and registered with MathJax by `double-struck.js`),
so `\mathbb{}` gives a double-struck glyph for
every Latin letter, small or capital: `$\mathbb{w} = (w_1,\ w_2)$`. The capitals
come from the same font, so `\mathbb{R}` looks like `\mathbb{w}`. A deck that
uses no `\mathbb{}` never downloads the font. The font also carries each letter
at its own Unicode code point (𝕨 is U+1D568), so text outside MathJax can use
it too, for example a diagram filter that embeds it in an SVG. To rebuild it,
see [`tools/double-struck`](tools/README.md#double-struck).

## License

MIT — see [LICENSE](LICENSE). Theme derived from
[quarto-revealjs-clean](https://github.com/grantmcdermott/quarto-revealjs-clean)
(MIT) by Grant McDermott.
