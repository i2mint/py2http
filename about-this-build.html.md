# About this build

This documentation was built on **2026-12-18 15:00 UTC** from commit eba8c74 on branch master, for **py2http 0.1.80** (from setup.cfg).

#### NOTE
Nothing suggests a mismatch: the tree was clean at the commit above, and the documented version is the one on PyPI.

## Source

|                     |                                          |
|---------------------|------------------------------------------|
| Commit              | eba8c74b1cd7d590b9b73826407dad7cdca9409c |
| Branch              | master                                   |
| Tags at this commit | 0.1.80                                   |
| Working tree        | clean                                    |
| Remote              | https://github.com/i2mint/py2http        |

## Continuous integration

|              |                                                                               |
|--------------|-------------------------------------------------------------------------------|
| Repository   | i2mint/py2http                                                                |
| Run          | 50321026399                                                                   |
| Ref          | refs/heads/master                                                             |
| Event commit | 848ce2375454f175ac69be2604ae03b494d6c645 (in the history of the built commit) |

## Tools

|          |         |
|----------|---------|
| epythet  | 0.2.26  |
| Sphinx   | 9.1.1   |
| docutils | 0.22.4  |
| Python   | 3.12.16 |

## Configuration as resolved

|               |                                         |
|---------------|-----------------------------------------|
| theme         | auto (Sphinx theme sphinxawesome_theme) |
| accent        | #186a23                                 |
| api_generator | autosummary                             |
| ignore        | tests/, scrap/, examples/               |
| agent_outputs | true                                    |
| aggregates    | md                                      |
| ai_artifacts  | true                                    |

## Package on PyPI

Latest release: 0.1.80, the same as the documented version.

## Reproduce

```bash
git clone https://github.com/i2mint/py2http && cd py2http
git checkout eba8c74b1cd7d590b9b73826407dad7cdca9409c
pip install "epythet==0.2.26"
epythet quickstart . --ignore tests/ scrap/ examples/
```

The same data, for machines: build_info.json (schema version 1).
