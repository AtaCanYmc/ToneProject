# Contributing to Tone

Bug reports, firmware changes, client improvements and documentation fixes are welcome. For a larger change, open an issue first so the approach can be agreed before you build it.

## Set up

You need Python 3.10 or newer. Firmware work also needs [PlatformIO](https://platformio.org/).

```bash
git clone https://github.com/AtaCanYmc/ToneProject.git
cd ToneProject
python3 -m venv .venv
source .venv/bin/activate  # Windows: .venv\Scripts\activate
make terminal-install docs-install
```

## Check your change

Run the checks for the part you changed. CI runs all of them on every pull request.

| You changed | Run |
| :--- | :--- |
| `libs/ToneTerminal/` | `make test` |
| `libs/ToneOS/` | `make firmware-build firmware-build-c3` |
| `docs/`, `site/` or `assets/` | `make docs-build` |

`make docs-serve` builds the website and serves it at `http://localhost:8000`. The build stops if a local link or anchor is broken.

Firmware changes that affect input, LEDs or Bluetooth also need a test on a real board. Say which board you used in the pull request.

## Keep documentation in step

The Markdown files in `docs/` are the only source for the published guides. If you change pins, packets, modes or timing, update the matching guide in the same pull request. Describe planned behavior as planned.

## Commits and pull requests

Commit messages follow [Conventional Commits](https://www.conventionalcommits.org/), for example `fix(firmware): restart advertising after disconnect`. The scopes in use are `firmware`, `terminal`, `docs`, `site` and `ci`.

Keep each pull request to one topic. Explain what changed, why, and how you checked it.
