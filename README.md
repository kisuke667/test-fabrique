# test-fabrique

Demo 4-en-1 : fabrique scout, writer, reviewer, PR.

[![CI](https://img.shields.io/badge/build-passing-brightgreen)](https://github.com/kisuke667/test-fabrique/actions)
[![Version](https://img.shields.io/badge/version-0.1.0-blue)](https://github.com/kisuke667/test-fabrique/releases)
[![License](https://img.shields.io/badge/license-MIT-green)](./LICENSE)

## Pourquoi

Depot de test pour valider la chaine deleguee 4-en-1 (scout web + context7, writer, reviewer, PR).

Sources scout : https://repoclip.io/blog/how-to-write-a-github-readme et https://docs.github.com/en/repositories/managing-your-repositorys-settings-and-features/customizing-your-repository/about-readmes

## Installation

Pre-requis : Python 3.12+.

```bash
git clone https://github.com/kisuke667/test-fabrique.git
cd test-fabrique
python3 -m venv /tmp/venv && source /tmp/venv/bin/activate
```

## Usage

Exemple minimal :

```bash
python3 cli.py --name WORLD
# hello WORLD
```

Exemple avance :

```bash
python3 cli.py --name Hermes
# hello Hermes
```

## Structure

```text
.
├── README.md
└── cli.py
```

## Contributing

PR vers `master` depuis une branche `feat/*`. Un commit conventionnel par PR.

## Licence

MIT. Voir `LICENSE` si present, sinon considere MIT.
