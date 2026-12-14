# Research ideas: find a gap worth working on

Follow this when the user wants a research idea, topic, gap, project title or dataset. Look online every time. If the user names a field, stay in it; otherwise cover computer science and finance.

## Where to look

Use the routes that fit the request, usually 2 or 3 of them.

**1. Survey papers (start here for a new field).** One survey covers many papers and says where the gaps are.
- `https://export.arxiv.org/api/query?search_query=ti:survey+AND+all:%22TOPIC%22&max_results=5&sortBy=submittedDate`
- Web search: `survey on TOPIC` or `TOPIC literature review`

**2. Future Work sections.** Open 3 to 5 recent papers on the topic and read "Limitations", "Future Work" and the conclusion. Note what the authors say is unfinished, with the paper it came from.

**3. New arXiv papers.** Lists change every working day.
- Machine learning: `https://arxiv.org/list/cs.LG/new`
- Finance: `https://arxiv.org/list/q-fin/new`
- Others follow the same pattern: cs.AI, cs.CL, cs.CV, cs.CR, stat.ML

**4. Papers with code.** Papers with Code has closed and its address now opens Hugging Face Papers. Use:
- Trending: `https://huggingface.co/papers/trending`
- Search: `https://huggingface.co/api/papers/search?q=KEYWORDS`

For a paper with code, ask: can this be improved, or tried on Indian data?

**5. Related papers.** Connected Papers (`https://www.connectedpapers.com`) draws a map from one paper. It needs a real browser, so use the user's Chrome or give them the link. Otherwise follow the paper's own reference list and search for papers that cite it.

**6. Start from data.** Find a dataset, then ask a question it can answer.
- Search: `https://www.kaggle.com/api/v1/datasets/list?search=KEYWORDS`
- Page: `https://www.kaggle.com/datasets/OWNER/NAME`
- Check the size, years covered, licence and where the data came from. Downloading may need the user's Kaggle login. For Indian topics, also try data.gov.in.

## Check each idea before suggesting it

- **Is it still open?** Search for the exact idea. If someone has done it, say so and change the angle or drop it. Never say "nobody has done this"; say "I found no paper on this in [sites searched]".
- **Can a student do it?** The data must be available, a normal laptop or free Colab should be enough, and it should fit the time they have.
- **Is it more than a swap?** "The same model on Indian data" is an idea only if there is a reason the result could differ, such as language, market rules or customer habits.

## What to return

Give the 3 best ideas, best first, in plain words. For each:

- The question, in one sentence
- The gap, and the paper that shows it (title, year, link)
- The data to use, with a link
- The first step to take this week
- The main risk

Then say which one you would choose and why. Cite only papers and datasets you opened.
