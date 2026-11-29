# Calmido for FreePBX / Asterisk (Caller ID Superfecta)

A source for [Caller ID Superfecta](https://github.com/FreePBX/superfecta) that marks a call as spam when
the Calmido community has reported its number. Dutch (+31), Belgian (+32) and Luxembourgish (+352)
numbers only; anything else is skipped without a request.

**What it does.** For each incoming call it asks the [REST endpoint](../../README.md#with-a-key-rest) about
that one number. When the verdict is `suspicious` it marks the call as spam in Superfecta and returns a
label (default `Spam (Calmido)`). For every other verdict it returns nothing, so the next source in your
scheme identifies the caller as before.

**What it does not do, on purpose.**

- It never returns a business name. The [API terms](../../terms/api-terms.md) (art. 5) allow a name only
  together with its source information, which a caller ID string cannot carry.
- It never says a number is safe. `empty` means no reports, not that the number is fine.
- It sends no number outside NL/BE/LU, and never puts a number in the URL.

## Install

1. Get a free key at [calmido.com/nl-en/developers](https://www.calmido.com/nl-en/developers). A key is for
   one installation: keep it on your PBX.
2. Copy [`source-Calmido.module`](source-Calmido.module) into the `sources` directory of the Superfecta
   module, usually `/var/www/html/admin/modules/superfecta/sources/`, and make it readable by the web user.
3. In FreePBX: **Admin → Caller ID Superfecta**, open a scheme, enable **Calmido**, paste the key.
   Set **Default_Country** if your national numbers are Belgian or Luxembourgish.

The PHP `curl` extension is needed; Superfecta needs it already.

## Settings

| Setting | Default | |
|---|---|---|
| `Calmido_Key` | | Your API key. Without it the source does nothing |
| `Default_Country` | `NL` | Country for a number in national format (`NL`, `BE`, `LU`). A number with a country code ignores it |
| `Spam_Label` | `Spam (Calmido)` | The text for a suspicious number. Keep `Calmido` in it: the terms ask you to name the source |

The request waits at most as long as Superfecta's own curl timeout (3 seconds if it has none): a call must
not wait for us. A refused or failed request returns nothing.

## Using it within the terms

- **Limits.** The free key allows 100 distinct numbers a day and 60 requests a minute. A repeat call from
  a number already looked up today does not count again. A busy PBX can reach the cap; the source then
  returns nothing until midnight UTC.
- **Attribution.** The label names Calmido. The number's Calmido page (`page_url`) is written to
  Superfecta's debug output next to the verdict; a handset cannot show a link.
- **Caching.** The terms allow keeping an answer for at most 24 hours. Superfecta and Asterisk can cache a
  caller ID name; keep that cache at 24 hours or less.
- **Your users.** Say in your own privacy notice that you use Calmido for caller information
  (terms, art. 7).

## Status

Checked against a stand-in for the API and a stub of Superfecta's base class: the verdicts, the number
formats, a missing or refused key, a rate limit and a timeout. **Not yet run on a live FreePBX.** If you try
it, please [open an issue](https://github.com/Calmido/phone-number-lookup-api/issues) (without phone
numbers) and say what version of FreePBX and Superfecta you have.

MIT licence, like the rest of this repository. The data the API returns is governed by the API terms.
