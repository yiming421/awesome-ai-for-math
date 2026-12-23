# Contributing

Open an issue with the paper and evidence of AI involvement, or send a pull request. Contributions from any country and mathematical field are welcome.

## Selection

Include recent original mathematics with a clear advance, such as a new construction, a counterexample, a sharper bound or a substantial case of an open problem. Explain what changed and which assumptions remain. Proof discovery, mathematical computation and substantial formalization qualify. Editing or translation alone falls outside the collection.

Use a versioned manuscript and a public author statement, project report or institutional account documenting AI involvement. Attribute the role precisely. A model mentioned in the acknowledgments may have had a limited role. Keep tentative leads in WATCHLIST.md until the evidence is available.

## Add or update a paper

1. Copy a record in papers.json. Use the same ten keys. Set code to an empty string if there is no public artifact. Use source for the AI disclosure. It can be the paper page itself.
2. Set status to Paper, Lean or In progress using the README definitions. Put assumptions, theorem numbers and gaps between the paper and code in scope. Include a source for corrections. Record newer versions in the existing entry when they cover the same result.
3. Set updated to the review date. Run `python3 build.py` and `python3 build.py --check` with Python 3.9 or newer. Commit both the JSON and generated README. The check validates structure, unique paper URLs and consistency. Manually check source content and links.
4. For a separate replay, add the evidence specified in VERIFICATION.md. Never infer semantic equivalence from a successful build.

If a result is withdrawn or a material gap is documented, move it to WATCHLIST.md with a dated correction and source. Retain the original link so readers can trace the change.
