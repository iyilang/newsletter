# Contributing

Issues and pull requests are welcome: a correction to an issue, a fix to the design, or a
question about how something should work.

## Before you start

- For anything bigger than a fix, open an issue first and say what you want to change.
- Security problems go through [SECURITY.md](SECURITY.md), never a public issue.
- iyi's [code of conduct](https://github.com/iyilang/iyi/blob/master/CODE_OF_CONDUCT.md)
  applies here.

You need no account or credential beyond GitHub to work on anything in this repository.

## House rules

These hold for everything here: pages, emails, issues and documents.

- **Every number has a source.** A number or a claim about iyi comes from the iyi README or
  another file in [iyilang/iyi](https://github.com/iyilang/iyi), and the issue's Sources
  section says where. If you cannot find it there, leave it out.
- **No hostnames of our own.** Pages link to their own routes with relative URLs. Links in
  emails are built from the configured base URL, because the newsletter's address will
  change. The only absolute links are the iyi project's sites in the shared masthead and
  footer, and `site_test.iyi` holds that list.
- **Nothing loaded from another host.** Fonts are local files and images are local files.
- **The look is iyi.dev's.** Colours, type, masthead and footer follow iyilang/website;
  change a token there first, then here.
- **No em dashes or en dashes.** Use a comma, a colon, parentheses or a full stop.
- **No emoji as icons.**
- **Photographs are generated, and the prompt is kept.** No text, logos or real people in an
  image. Add the prompt to `docs/plans/newsletter/images/PROMPTS.md`, and the generator and
  its terms to `NOTICE`.

## Checks

You need Node 18 or later and a browser.

```sh
node docs/plans/newsletter/tools/check.mjs
```

checks the mock without a browser: no external URL, no hostname, every font embedded, every
image present, and no em dash or en dash. CI runs the same check on every pull request. If
you change a font, rebuild the embedded copy with
`node docs/plans/newsletter/tools/inline-fonts.mjs`.

Then open `docs/plans/newsletter/mockup.html` and click through the screens you touched.
[`docs/plans/newsletter/README.md`](docs/plans/newsletter/README.md) lists every screen.

## Pull requests

- One change per pull request. Say what changed and how you checked it. For a visual change,
  add screenshots at a desktop width and a phone width.
- Pull requests are merged with a merge commit.
- By submitting a contribution you agree that it is licensed under the Apache License 2.0, as
  section 5 of the licence says.
