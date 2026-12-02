# Strings & the Early Universe: bootcamp notebooks

Notebooks for the bootcamp of the Strings & the Early Universe lab on [Rakiura](https://labs.rakiura.co). The lab maps the landscape of heterotic string models built from free fermions: it builds every model in a family, names each model's gauge group, and counts what the models have in common.

## Notebooks

| Notebook | What you do | Open |
|---|---|---|
| [01_build_layer1_order2.ipynb](notebooks/01_build_layer1_order2.ipynb) | Build every Layer 1, Order 2 gauge model by hand, name each gauge group, count the models and compare with the lab's published table. | [Colab](https://colab.research.google.com/github/Rakiura-Inc/strings-early-universe/blob/main/notebooks/01_build_layer1_order2.ipynb) |

Each notebook installs what it needs in its first cell and runs in about a minute in Colab. Nothing downloads.

## The papers behind them

- M. Robinson, G. Cleaver and M. Hunziker, *Free Fermionic Heterotic Model Building and Root Systems*, Mod. Phys. Lett. A 24, 2703 (2009), [arXiv:0809.5094](https://arxiv.org/abs/0809.5094).
- D. Moore et al., *Systematic Investigations of the Free Fermionic Heterotic String Gauge Group Statistics: Layer 1 Results*, Mod. Phys. Lett. A 26, 2411 (2011), [arXiv:1107.5758](https://arxiv.org/abs/1107.5758).
- D. Moore, J. Greenwald and G. Cleaver, *Gauge Models in D Dimensions* (2013), [arXiv:1302.5353](https://arxiv.org/abs/1302.5353).

## The package

`ffmodels` holds the plumbing the notebooks share: listing the charge vectors a sector allows (`ffmodels.charges`), splitting gauge roots into the simple groups they belong to (`ffmodels.groups`), and recording answers for the hand-in (`ffmodels.record`, `ffmodels.portal`). The physics a member learns is written out in the notebooks themselves.

## Working on this repository

You need [uv](https://docs.astral.sh/uv/getting-started/installation/).

```bash
make local   # install everything and open Jupyter Lab
make test    # run the tests
make lint    # run every git hook on every file
make run     # run every notebook headless, with blank answers
```

Committed notebooks carry no outputs. The tests run each notebook's own functions, so the method a member reads is the method tested.

## Licence

MIT. See [LICENSE](LICENSE).
