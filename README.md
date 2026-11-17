# the iyi newsletter

The newsletter for [iyi](https://iyi.dev), the programming language. A reader subscribes
with a confirmation email, reads past issues in an archive, and leaves from any issue in one
click. A small admin is where an issue is written and sent.

## Status

Nothing is built yet. The design comes first, as a clickable mock in a pull request, and the
service follows it.

## Where it fits

iyi is developed in the open under the [iyilang](https://github.com/iyilang) organisation:

- [iyilang/iyi](https://github.com/iyilang/iyi): the language, its compiler and its standard
  library
- [iyilang/website](https://github.com/iyilang/website): the iyi website
- [iyilang/packs](https://github.com/iyilang/packs): iyipacks, the directory of iyi packages
- iyilang/newsletter: this repository

The newsletter writes about iyi itself. Every number in an issue comes from the iyi README or
another file in iyilang/iyi, and the issue says which.

## How it will run

The service will be an iyi program. Maintainers deploy it, and nothing in this repository
needs their accounts.

It starts on a temporary Firebase Hosting address and moves to its own domain later, so no
address is written into the code or the emails. The service reads these from configuration:

| Setting | What it is |
|---|---|
| `BASE_URL` | The public address. Every link in an email is built from it. |
| `FROM_ADDRESS` | The address issues are sent from. |
| `DATABASE_URL` | Where subscribers and issues are kept. |

## Contributing

Issues and pull requests are welcome. [CONTRIBUTING.md](CONTRIBUTING.md) has the house rules,
and [SECURITY.md](SECURITY.md) says how to report a vulnerability privately.

## Licence

Apache License 2.0. See [LICENSE](LICENSE).
