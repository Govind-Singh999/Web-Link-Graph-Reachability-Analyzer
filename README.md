# Web Link Graph Reachability Analyzer

**GOVIND AI LABS — Govind Singh Kushwah**

Analyze a supplied directed web-link graph to find reachable pages, unreachable nodes and shortest hop distances.

## Quick Start

Python 3.10+; standard library only.

```sh
python main.py examples/input.json
python -m unittest discover -s tests -v
```

## Verification

9 actual local tests passed; the CLI example matched expected output. See TEST_REPORT.txt. GitHub CI configured, not remotely verified. Invalid inputs exit 2.

## Scope and Limitations

Fictional data only. Offline graph of synthetic page IDs; no crawling, live SEO ranking or network access.

## Research Context and Attribution

- [scrapy/scrapy](https://github.com/scrapy/scrapy) — previously reported license metadata: BSD-3-Clause; research reference only.
- [unclecode/crawl4ai](https://github.com/unclecode/crawl4ai) — previously reported license metadata: Apache-2.0; research reference only.

Independently written with AI assistance; no upstream code, models, data or assets copied or bundled. Original upstream licenses remain unchanged. Original contribution: MIT, as authorized by the repository owner.

Original contribution: MIT (see LICENSE). Upstream licenses and attribution remain unchanged.
