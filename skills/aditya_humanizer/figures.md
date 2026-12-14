# Figures: diagrams and charts in the style of a research paper

Follow this whenever a slide, PDF or report needs a diagram or chart, and when the user asks for a figure alone. In a deck, use at least one real figure where the content has a process, comparison or numbers. Do not add one just to fill space.

## 1. Look at real figures first

Open 2 or 3 and note the layout, not only the topic. Borrow the idea of the layout; never copy or trace a paper's figure. If the user wants the original figure itself, cite it and check its licence.

- Method diagrams: figures in papers on the topic, at `https://ar5iv.labs.arxiv.org/html/ID` or `https://huggingface.co/papers/trending` (Papers with Code has closed and opens this page)
- Charts with code: `https://matplotlib.org/stable/gallery/index.html`, `https://python-graph-gallery.com/`, `https://seaborn.pydata.org/examples/index.html`
- TikZ diagrams: `https://texample.net/`

## 2. Choose the tool

| Need | Use |
|---|---|
| Diagram in a PPT | PowerPoint shapes and connectors, so the user can edit every box |
| Diagram for a PDF or report | PowerPoint shapes exported to PDF or PNG, or a `.drawio` file the user can open at app.diagrams.net |
| Chart in a PPT | Native PowerPoint chart for bars and lines; matplotlib picture for histograms and other special plots |
| Chart in a PDF or report | matplotlib, saved as PDF or at 300 dpi; seaborn if it is installed |
| Interactive chart for a web page | Plotly |
| LaTeX or Overleaf paper | TikZ code, for the user to compile in Overleaf |
| Figma | Only if the user asks for it |

Check that a library is installed before relying on it, and ask before installing anything.

## 3. Choose the form from the message

- Steps or a method: boxes and arrows, left to right
- Two phases: two bands, with the setup (training) on top and the flow (testing) below, joined by one arrow where the trained model is used
- Inputs, data or repeated parts: a small grid of equal squares
- Amounts by category: bar chart, sorted unless the order means something
- Spread of one value: histogram
- Change over time: line chart
- Link between two values: scatter plot

## 4. Style

- **One main colour** for the part that matters and grey for the rest. Orange `#E07B39` with greys `#4A4A4A`, `#9A9A9A` and `#E6E6E6` is the default. In a deck, use the template's accent colour instead.
- **Same box size, same gaps, same line thickness.** Place everything on a grid and calculate positions; do not judge them by eye.
- Flat colour only: no shadows, gradients, 3D or icons that add nothing.
- Arrows go one way, meet the edge of the box and never cross text.
- Two to four words in a box. Put explanation in the caption.
- Charts: name the axes and units, start bars at zero, remove the top and right borders, and label values directly when there are only a few.
- Do not rely on colour alone; add a label, so the figure still works in black and white.
- Times New Roman and bold, matching the deck. Text must be readable at the size it will be shown.
- Caption below: "Figure 1. What it shows, and the main finding." Add the data source there in a PDF, or on the last slide in a deck.

## 5. Honesty

Plot only real numbers from the user or a cited source. Never invent data to make a chart look good. If a sample is needed to show the design, write "Example data" on the figure itself.

## 6. Check before sending

View the figure as an image at its final size. Fix uneven gaps, text touching a box edge, crossing arrows and weak contrast. Give the editable version (PPTX, `.drawio` or the Python script) together with the picture.
