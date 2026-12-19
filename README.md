# the iyi newsletter

[![Net CI time saved in this repository over the last 30 days](https://metrics.stoop.build/b/juy6so54vmyitayjbky5wpxe53.svg)](https://github.com/iyilang/newsletter/actions/workflows/stoop-report.yml)

The newsletter for [iyi](https://iyi.dev), the programming language. A reader subscribes
with a confirmation email, reads past issues in an archive, and leaves from any issue in one
click. A small admin is where an issue is written and sent.

## Status

The public landing page and empty archive are built. Subscription is not open yet;
the service does not send email or store subscriber addresses.

The pages wear the shared iyi site chrome, the same head, masthead, scheme switch and footer
as iyi.dev, the guides, the docs, iyipacks and try, with iyi.dev's colour tokens and its two
faces, Mona Sans and JetBrains Mono. The chrome lives in
[iyilang/website](https://github.com/iyilang/website) and is vendored here into
`public/chrome` from an exact commit, which `public/chrome/chrome.lock` records and CI
checks; [CONTRIBUTING.md](CONTRIBUTING.md) says how to pull a newer one. Its buttons,
headings and the subscribe form's card come from the kit's content layer. A first visit
follows the reader's light or dark system setting until the masthead switch is pressed; the
choice is then remembered and, served from newsletter.iyi.dev, shared with the other iyi
sites. The heart mascot stays on the landing page, and the newsletter's own pages, Subscribe
and Archive, are reached from the row under the masthead.
[`docs/preview/serve.iyi`](docs/preview/serve.iyi) runs every page and state locally
without sending mail.

The original design is a clickable mock of every page and email in
[`docs/plans/newsletter/`](docs/plans/newsletter/), in its earlier look. Open
`docs/plans/newsletter/mockup.html` in a browser: it needs no network and no account, and the
bar at the foot of every page reaches every screen. That folder's
[README](docs/plans/newsletter/README.md) lists the screens and the questions the design
leaves open.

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

It starts on a temporary Firebase Hosting address and moves to newsletter.iyi.dev, so the
address is read from configuration and not written into the pages or the emails. The
service reads these from configuration:

| Setting | What it is |
|---|---|
| `BASE_URL` | The public address. Every link in an email, and the canonical link of a page, is built from it. Where it is unset, as in the tests, a page names `https://newsletter.iyi.dev`. |
| `FROM_ADDRESS` | The address issues are sent from. |
| `DATABASE_URL` | Where subscribers and issues are kept. |

## Known limits before public launch

The service-wide mail budget can be exhausted by a single caller using distinct
addresses. The staging allowlist limits mail to configured test recipients; it
is not a source-based abuse control. A source or challenge gate is required
before unrestricted signup.

The inbox page is the same for new and confirmed addresses, but response time
and failures may reveal membership. No timing resistance has been established.

A pending address may have two live confirmation hashes. A failed or ambiguous
resend leaves the earlier link usable. A further request creates a new token and
reservation, consumes quota, and uses a new provider idempotency key. It does
not replay an earlier request.
`/health` reports process liveness; `/ready` reports whether subscribing is
configured and the database answers. When a configured database is unavailable
at startup, migration fails and the process does not bind. It must restart
after the database recovers; the public pages do not remain available during
that cold-start failure.


## Contributing

Issues and pull requests are welcome. [CONTRIBUTING.md](CONTRIBUTING.md) has the house rules,
and [SECURITY.md](SECURITY.md) says how to report a vulnerability privately.

## Licence

Apache License 2.0. See [LICENSE](LICENSE). The fonts keep their own licence, the SIL Open
Font License 1.1, the mascot is the iyi project's mark, and the photographs in the design
mock are machine-generated: [NOTICE](NOTICE) has the terms for each.
