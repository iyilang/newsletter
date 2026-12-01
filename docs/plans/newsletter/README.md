# The iyi newsletter: design mock

`mockup.html` is a clickable mock of the newsletter's pages and emails: subscribing with a
confirmation email, the archive, an issue, unsubscribing, and a small admin for writing and
sending an issue. It has no backend. Nothing typed into it leaves the page.

## Open it

Open `mockup.html` in a browser, from the file system or from any static file server:

```sh
cd docs/plans/newsletter
python3 -m http.server 8000   # then open http://localhost:8000/mockup.html
```

It needs no network. The fonts are embedded in the file and the photographs are in
`images/`. Every screen is a hash route, and the bar at the foot of every page links to all
of them.

## Screens and states

| Route | What it shows |
|---|---|
| `#/` | Subscribe: what the newsletter is, the form, the latest issue, earlier issues, how subscribing works |
| `#/state/invalid` | The form refusing an incomplete address |
| `#/state/exists` | The form telling an already confirmed address that nothing was sent |
| `#/state/limited` | The form after too many attempts, with the time to try again |
| `#/inbox` | Check your inbox, with "Send it again" (press it twice to see its limit) |
| `#/email/confirm` | The confirmation email, HTML and plain text |
| `#/confirmed` | The page the confirmation link opens |
| `#/confirm-expired` | A confirmation link that was already used or is no longer valid |
| `#/archive` | Every sent issue, newest first |
| `#/issues/1`, `#/issues/2`, `#/issues/3` | One issue as a web page |
| `#/email/issue/3` | An issue as an email, with its one-click unsubscribe headers |
| `#/unsubscribe`, `#/unsubscribed` | The page an email's unsubscribe link opens: one button, then done |
| `#/admin` | Issues, their status, and the subscriber counts |
| `#/admin/compose` | Write an issue in Markdown with a live preview |
| `#/admin/send` | Send now or schedule, with the recipient count and a confirm step. A scheduled issue can be cancelled here or from the issues list. |

The empty states are one press away in the bar at the foot of the page: "Show the site
before any issue is sent" empties the archive and the landing page, and a mock with no
confirmed address shows the send screen refusing to send. "Add a confirmed address" gives
the send screen someone to send to.

To walk the whole reader path: type an address on `#/` and press Subscribe, open the
confirmation email from the note on the next page, press its button, then subscribe again
with the same address to see it refused.

## Placeholders, not hostnames

The newsletter starts on a temporary Firebase Hosting address and moves to its own domain
later, so no hostname is written anywhere in the mock.

- Pages link with relative URLs and their forms post to relative actions, so they work on
  either address unchanged.
- Emails cannot carry relative links. Every link in an email is built from
  `{base_url}`, which the app reads from configuration.
- `{from_address}`, `{token}` and `{subscriber_address}` are filled the same way.

The mock shows each placeholder as a highlighted token so nobody mistakes one for a real
address.

## The design

The newsletter is mail, and iyi's one rule is mail's oldest habit: a module is read by what
its envelope declares and is never opened for its body. So everything is built from a
sorting office: a kraft ground, square paper slips with ruled fields, a slate panel for
anything a machine printed, and photographs of envelopes, glassine windows and pigeonholes
under the same raking north light. The type is League Gothic for labels and titles, Literata
for reading, and Courier Prime for commands, numbers and form labels. One blue marks
everything you can press.

Each issue's photograph stands for its idea. The edit loop is a rack of thirty pigeonholes
with one empty: the twenty-nine modules nobody touched arrive as declarations. What an agent
reads is a fan of window envelopes showing only the address. Compiles for nine, runs on five
is nine envelopes, five of them postmarked.

## Questions this mock leaves open

- Telling someone on the page that an address is already subscribed also tells anyone who
  types that address whether it is on the list. The alternative is to answer every
  submission with "check your inbox" and send the subscriber a note instead.
- How long a confirmation link stays valid, and the real rate limits, are the server's to
  decide. The mock uses a short window only so the states can be seen.
- Emails should carry JPEG copies of the photographs: not every mail client shows WebP.

## Checks

```sh
node docs/plans/newsletter/tools/check.mjs
```

checks the file without a browser: no external URL, no hostname, every font embedded, every
image present, and no em dash or en dash. If you change a font in `fonts/`, rebuild the
embedded block with `node docs/plans/newsletter/tools/inline-fonts.mjs`.

The screenshots in `proof/` were taken in headless Chrome: `desktop-*` at 1440x900 and
`mobile-*` at 390x844 with touch. The desktop set follows one walk through the reader path and
then the admin path, in the order of their numbers.

## Credits

- Fonts, unmodified and under the SIL Open Font License 1.1: League Gothic (The League Gothic
  Project Authors), Literata (The Literata Project Authors), Courier Prime (The Courier Prime
  Project Authors). The licence texts are in `fonts/`. The files are the woff2 builds
  published in the `@fontsource` 5.3.0 packages.
- Photographs: generated for this project with OpenAI's gpt-image-2 model. `images/PROMPTS.md`
  records the prompt for each. No real person, logo or existing photograph was used as input.
  See `NOTICE` at the repository root for the terms they are published under.
