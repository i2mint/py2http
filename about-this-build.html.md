# About this build

This documentation was built on **2026-12-23 15:13 UTC** from commit 60cd3cc on branch master, for **py2http 0.1.81** (from setup.cfg).

#### NOTE
Nothing suggests a mismatch: the tree was clean at the commit above, and the documented version is the one on PyPI.

## Source

|                     |                                          |
|---------------------|------------------------------------------|
| Commit              | 60cd3cc6f598523ce2d0089bb2b390b1265124c3 |
| Branch              | master                                   |
| Tags at this commit | 0.1.81                                   |
| Working tree        | clean                                    |
| Remote              | https://github.com/i2mint/py2http        |

## Continuous integration

|              |                                                                               |
|--------------|-------------------------------------------------------------------------------|
| Repository   | i2mint/py2http                                                                |
| Run          | 51365216006                                                                   |
| Ref          | refs/heads/master                                                             |
| Event commit | 7583396c248244ba64411f93dde6a990797eb5f6 (in the history of the built commit) |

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

Latest release: 0.1.81, the same as the documented version.

## Reproduce

```bash
git clone https://github.com/i2mint/py2http && cd py2http
git checkout 60cd3cc6f598523ce2d0089bb2b390b1265124c3
pip install "epythet==0.2.26"
epythet quickstart . --ignore tests/ scrap/ examples/
```

The same data, for machines: build_info.json (schema version 1).
