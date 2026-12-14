# aditya_humanizer

A Claude Code plugin that rewrites or writes text in the style of real research papers and Wikipedia, using real sources. It also:

- explains text and PDFs in simple English
- designs slide decks using SlidesCarnival and Slidesgo templates as the reference
- draws paper-style diagrams and charts
- finds research ideas, gaps and datasets

It does not promise to pass AI detectors.

## Install

In Claude Code, run these one at a time:

```
/plugin marketplace add Adityacholan/aditya-humanizer
/plugin install aditya_humanizer@aditya_humanizer
```

Restart Claude Code if the skill does not appear.

## Use

```
/aditya_humanizer:aditya_humanizer <your text or request>
```

Or just ask, for example "humanize this paragraph" or "explain this PDF in simple English".

## Optional: use your own papers

Put PDFs in a folder named `research-template` in your working directory. The skill checks them before going online. Text extraction needs Python and `pip install pymupdf`.

## Change the slide style

Section 5 of `skills/aditya_humanizer/slides.md` sets a fixed style (Times New Roman, all bold, a participant table on the title slide). Edit it to suit you.
