# Calmido Phone Number Lookup API

[![MCP Registry](https://img.shields.io/badge/dynamic/json?url=https%3A%2F%2Fregistry.modelcontextprotocol.io%2Fv0%2Fservers%3Fsearch%3Dcom.calmido&query=%24.servers%5B0%5D.server.version&prefix=v&label=MCP%20Registry&color=10C186)](https://registry.modelcontextprotocol.io/v0/servers?search=com.calmido)
[![Glama connector](https://glama.ai/mcp/connectors/com.calmido/phone-number-lookup/badges/score.svg)](https://glama.ai/mcp/connectors/com.calmido/phone-number-lookup)
[![Latest release](https://img.shields.io/github/v/release/Calmido/phone-number-lookup-api?color=10C186)](https://github.com/Calmido/phone-number-lookup-api/releases)
[![Licence: MIT](https://img.shields.io/github/license/Calmido/phone-number-lookup-api?color=10C186)](LICENSE)

**Know who is really calling before you answer.** For any Dutch (+31), Belgian (+32) or
Luxembourgish (+352) number, the API returns the verdict from user reports, the number of reports,
the most reported category and the registered business.

| | |
|---|---|
| **Live** | MCP endpoint `https://www.calmido.com/api/mcp`: open, no account, no key: 50 distinct numbers a day |
| **Live** | REST endpoint `POST https://api.calmido.com/developer/v1/lookup` with a free key. Same numbers in, same fields out |
| **Docs** | [calmido.com/nl-en/developers](https://www.calmido.com/nl-en/developers) for the key and the MCP setup, [the reference](https://www.calmido.com/nl-en/developers/reference) for answers, errors, limits and rules; this repository holds the [OpenAPI spec](openapi.yaml) (copied to [calmido.com/openapi.yaml](https://www.calmido.com/openapi.yaml): change both in the same go), examples, the changelog and the [API terms](terms/api-terms.md) |

## What you get

For call-screening and caller-ID apps, CRMs and telephony tools, and AI assistants that need to answer
"who is calling?" for a Dutch, Belgian or Luxembourgish number. One number in, one verdict out
(the call is in the [Quick start](#quick-start), no key needed):

```json
{
  "number": { "e164": "+31183554004", "country": "NL" },
  "verdict": "suspicious",
  "report_count": 40,
  "top_category": null,
  "page_url": "https://www.calmido.com/nl-en/directory/31183554004"
}
```

Shortened; the [full answer](#output) also has `restricted` and a quotable `summary`. Counts change as
people report.

## Quick start

The MCP endpoint speaks [Model Context Protocol](https://modelcontextprotocol.io) over Streamable
HTTP, stateless. One tool, `lookup_phone_number`. You can call it from any HTTP client:

```sh
curl -s https://www.calmido.com/api/mcp \
  -H 'content-type: application/json' \
  -H 'accept: application/json, text/event-stream' \
  -d '{"jsonrpc":"2.0","id":1,"method":"tools/call","params":{"name":"lookup_phone_number","arguments":{"number":"+31 183 554 004","language":"en"}}}'
```

Dependency-free examples in [examples/](examples/): [curl](examples/lookup.sh),
[Python](examples/lookup.py) (standard library only), [Node.js](examples/lookup.mjs) (18 or later),
[Go](examples/lookup.go) (standard library only) and [PHP](examples/lookup.php) (8 with curl).
To click through it instead: import the [Postman collection](examples/calmido.postman_collection.json)
(MCP lookup without a key, REST lookup and usage with your free key in the `apiKey` variable). Postman and
Bruno both open it.

### In Claude, ChatGPT or Cursor

No account and no key. Then ask "Who called me from +31 20 123 4567?" or "Is 0900 123 4567 a scam?".

| | How |
|---|---|
| **Claude** (claude.ai, desktop) | Open [Calmido in the Claude directory](https://claude.ai/directory/calmido) and choose Connect. Or add it by hand: Settings, Connectors, Add custom connector, address `https://www.calmido.com/api/mcp`, no sign-in. Set the read-only tool to Always allow, and switch Calmido on in the conversation under + and Connectors |
| **Claude Code** | `claude mcp add --transport http calmido https://www.calmido.com/api/mcp` |
| **ChatGPT** | Open [Calmido in the ChatGPT directory](https://chatgpt.com/plugins/plugin_asdk_app_6aa94399c8dc81919cb0f76e2c0b37e1) and choose Install plugin. In each conversation, pick Calmido through + or type `@Calmido`, or ChatGPT searches the web instead |
| **Cursor** | Add to `~/.cursor/mcp.json` (or `.cursor/mcp.json` in a project): `{ "mcpServers": { "calmido": { "url": "https://www.calmido.com/api/mcp" } } }` |
| **Any other MCP client** | The same address, Streamable HTTP, no authentication; most clients take the `mcpServers` JSON shown for Cursor |

The steps for Claude and ChatGPT, with what we store (not what you look up), are on
[calmido.com/nl-en/ai-assistants](https://www.calmido.com/nl-en/ai-assistants).
Listed in the MCP Registry as `com.calmido/phone-number-lookup`.

### With a key (REST)

Get a free key at [calmido.com/nl-en/developers](https://www.calmido.com/nl-en/developers). A key
belongs to a Calmido account: say what you are building, confirm your e-mail address with the code we
send you, declare that you build from the European Economic Area, and accept the API terms. There is
one key per mailbox (`+tags` and Gmail dots count as the same mailbox), and at most 3 per company
domain. The key is shown once; keep it on your server. On
[the account page](https://www.calmido.com/nl-en/developers/account) you see the key by its prefix and
today's count, and you replace or delete it. The number goes in the body, never in the URL, so it does
not end up in access logs. Call the endpoint from your server: the key must stay secret, and browsers
on other sites get no CORS headers.

```sh
curl -s https://api.calmido.com/developer/v1/lookup \
  -H "x-api-key: $CALMIDO_API_KEY" \
  -H 'content-type: application/json' \
  -d '{"number":"+31 183 554 004","language":"en"}'
```

The answer is the object under [Output](#output). Errors are `{ "error": "…", "message": "…" }`:
branch on `error`, read `message`, which may be reworded. `invalid_request` (400, the body is not a
JSON object), `invalid_number` (400), `missing_key` or `invalid_key` (401), `body_too_large` (413, body
over 1 KiB), `rate_limited` (429, with `Retry-After`). Today's count:
`GET /developer/v1/partner/usage` with the same header. The full contract is in [openapi.yaml](openapi.yaml);
Python: `pip install calmido` ([PyPI](https://pypi.org/project/calmido/), [docs](clients/python/README.md)).
Examples in [curl](examples/rest-lookup.sh), [Python](examples/rest-lookup.py),
[Node.js](examples/rest-lookup.mjs), [Go](examples/rest-lookup.go) and [PHP](examples/rest-lookup.php).
To test your handling of every verdict without calling the API, use the made-up
[example answers](examples/answers/).

## Input

| Argument | Required | |
|---|---|---|
| `number` | yes | International (`+31 20 123 4567`, `0031…`, `31201234567`) or national (`020 123 4567`). Spaces, dashes and brackets are ignored |
| `country` | no | ISO 3166-1 alpha-2 (`NL`, `BE`, `LU`, either case) for a national number. Tried first; without it, or if the number is not valid there, NL, then BE, then LU are tried |
| `language` | no | `nl`, `en` or `fr`: the language of `summary`, `top_category` and the page at `page_url`. Default `en` |

The number must be valid and dialable. An unallocated range is refused with an error that says so,
not guessed.

## Output

`structuredContent` of the MCP tool result, and the body of a REST answer:

```json
{
  "number": {
    "e164": "+31183554004",
    "national": "0183 554 004",
    "international": "+31 183 554 004",
    "country": "NL"
  },
  "verdict": "suspicious",
  "report_count": 40,
  "last_reported_on": 1789169400000,
  "top_category": null,
  "restricted": false,
  "page_url": "https://www.calmido.com/nl-en/directory/31183554004",
  "summary": "40 people reported this number. Based on user reports about the calls; numbers can be spoofed or reassigned, and no reports does not mean a number is safe. The reports themselves, their dates and the full picture are at https://www.calmido.com/nl-en/directory/31183554004"
}
```

| Field | |
|---|---|
| `verdict` | One of the eight values below |
| `report_count` | Reports on the number |
| `last_reported_on` | When the newest report was made, in milliseconds since the Unix epoch (UTC), or `null` when there are none; format it yourself. Most reports are months old: weigh a verdict by its age as well as by its count |
| `top_category` | The most reported category, in the requested language, or `null`: one of the [ten values below](#categories) |
| `business` | `null`, or `{ "name", "sources": [{ "name", "url", "licence", "licence_url" }] }`: the registered business and where its name comes from |
| `restricted` | `true` when the identity behind the number was erased on request; `verdict` is then always `restricted` |
| `page_url` | The number's page, with the reports, their dates and the way to dispute them |
| `summary` | One sentence you may quote, with a link to `page_url` |

### Verdicts

A verdict describes the calls people reported from a number, not the person or business holding it.
Numbers are spoofed and reassigned. The one verdict not read from the reports is `spoofed`, which we set
ourselves. Treat a value you do not know as `neutral`.

| `verdict` | Meaning |
|---|---|
| `suspicious` | The reports place the number in an elevated or high threat band |
| `safe` | Reported, and even the cautious end of the estimate stays below the warning line |
| `neutral` | Reported, but not enough to say either way |
| `business` | No reports, and the number belongs to a registered business. Also for a business Calmido does not rate, such as our own test-call number: its reports are kept, but the answer counts none |
| `spoofed` | The number is the business's own, and scammers often show it while pretending to be that business (a bank, for example). Set by Calmido, not read from the reports: those are about the scammers. The Calmido apps show it as **Attention**. Tell the user to call back on a number they look up themselves |
| `empty` | No reports and no business. **This does not mean the number is safe** |
| `restricted` | The identity was erased on request. Reports still count; no business name is returned |
| `unavailable` | The directory could not be read just now. Ask again later; this never means "no reports" |

### Categories

`top_category` is `null` or one of these, spelled exactly so:

| `en` | `nl` | `fr` |
|---|---|---|
| `Telemarketing` | `Telemarketing` | `Démarchage téléphonique` |
| `Robocall` | `Robottelefoontje` | `Appel automatisé` |
| `Recruitment` | `Werving` | `Recrutement` |
| `Phishing` | `Phishing` | `Hameçonnage` |
| `Spoofing` | `Spoofing` | `Usurpation de numéro` |
| `Harassment` | `Intimidatie` | `Harcèlement` |
| `Callback fraud` | `Terugbelfraude` | `Fraude au rappel` |
| `Scam` | `Oplichting` | `Arnaque` |
| `Silent call` | `Stil gesprek` | `Appel silencieux` |
| `Keeps calling` | `Blijft bellen` | `Rappelle sans cesse` |

Base a warning on `verdict`, not on `top_category`: many `suspicious` numbers have no category. The wording can
change, so treat a value you do not know as `null`.

## How the data may be used

The rules hold for every way in, and are part of the [API terms](terms/api-terms.md). They are on
[calmido.com/nl-en/developers/reference](https://www.calmido.com/nl-en/developers/reference#rules):
one number per lookup, no bulk, keep an answer for at most 24 hours, and more.

## Limits

| | Limit |
|---|---|
| **MCP, no key** | 50 distinct numbers a day per caller; a number already looked up that day does not count again. The day ends at midnight in Amsterdam, and a free key lifts the cap. Per address also: a burst of at least 30 lookups, then 60 per minute, counted per server, and there is more than one |
| **Free key** | 100 distinct numbers per day, 60 requests per minute. Asking for a number already looked up today does not count again and never fails on the daily cap |

The day ends at midnight UTC. Each keyed answer carries `X-RateLimit-Limit`,
`X-RateLimit-Remaining` (distinct numbers left today) and `X-RateLimit-Reset` (Unix seconds: midnight,
or the end of the minute when the per-minute limit refused the request). Need
more? Write to [support@calmido.com](mailto:support@calmido.com) with what you are building.

## Versions and changes

The REST path carries the major version (`/developer/v1/`). Within v1, as article 9 of the
[API terms](terms/api-terms.md) says:

- **New fields** and better coverage roll out without notice. Ignore fields you do not know.
- **Breaking changes** are announced in the [changelog](CHANGELOG.md) and by e-mail to key holders
  before they apply. Without a key, follow them here: each dated changelog entry is a
  [GitHub release](https://github.com/Calmido/phone-number-lookup-api/releases) with the same date as its
  tag, so *Watch → Custom → Releases* mails you when the API changes.
- **Live status:** [status.calmido.com](https://status.calmido.com). There is no availability guarantee.

## Data and privacy

- **What we store about you:** without a key, no account and no lookup record. Your address stays in
  memory for at most ten minutes after your last request, for rate limiting. For the daily limit, a
  daily code made from it with a secret key stays in memory until midnight (Amsterdam). We treat that
  code as personal data. With a key: the Calmido account it belongs to,
  your e-mail address, what you are building, your site if you gave one, your EEA declaration, which
  terms you accepted and when, your plan, and a hash of the key with its first characters (never the
  key itself). After you replace a key, the old key's hash is kept until the old key stops working.
  Your daily counts (how many distinct numbers, never which) are kept for 12 months. A free key
  unused for 12 months is deleted, and we write to you 30 days before. A key revoked for misuse keeps
  its address from getting a new key for 24 months.
- **What we store about the numbers you look up:** nothing. No lookup record is written. To count
  distinct numbers per day, we keep an unreadable fingerprint of each in memory until midnight; only
  the count can be read back. A lookup through the API never moves a number up the directory's lists.
- **Where the data comes from:** reports from people (Calmido users and public reporting sites), as counts and categories, never as free text.
  Business names come from public sources such as Overture Maps, OpenStreetMap and the Belgian KBO
  register, and from businesses that claimed their number. Each answer names the source and licence
  of the business name.
- **Privacy statement:** [calmido.com/nl-en/privacy](https://www.calmido.com/nl-en/privacy).

## A number is wrong, or it is yours

**Never put a phone number in a GitHub issue here.** An issue is public, and a number in it is a
publication. Use the number's page instead:

- **The verdict is wrong:** the link under the verdict on the number's page.
- **The number is yours and you want it out:** write to [legal@calmido.com](mailto:legal@calmido.com).
- **Anything else about the API:** open an issue, without numbers, or write to
  [support@calmido.com](mailto:support@calmido.com).

## Licence

The examples and documentation in this repository are MIT-licensed. The data the API returns is not:
its use is governed by the rules of use and by the [API terms](terms/api-terms.md).

---

Calmido B.V. · [calmido.com](https://www.calmido.com)
