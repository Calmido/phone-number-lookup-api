# Calmido for FreePBX / Asterisk (Caller ID Superfecta)

A source for [Caller ID Superfecta](https://github.com/FreePBX/superfecta) that marks a call as spam when
the Calmido community has reported its number. Dutch (+31), Belgian (+32) and Luxembourgish (+352)
numbers only; anything else is skipped without a request.

**What it does.** For each incoming call it asks the [REST endpoint](../../README.md#with-a-key-rest) about
that one number. When the verdict is `suspicious` it marks the call as spam in Superfecta and returns a
label (default `Suspicious (Calmido)`). When it is `spoofed`, a business's own number that scammers often show
(a bank's, for example), it returns a label without marking the call as spam (default `Attention (Calmido)`).
For every other verdict it returns nothing, so the next source in your scheme identifies the caller as before.

**What it does not do, on purpose.**

- It never returns a business name. The [API terms](../../terms/api-terms.md) (art. 5) allow a name only
  together with its source information, which a caller ID string cannot carry.
- It never says a number is safe. `empty` means no reports, not that the number is fine.
- It sends no number outside NL/BE/LU and no internal extension, and never puts a number in the URL.
- It never blocks a call. Superfecta can, see [Blocking calls](#blocking-calls).

## Install

1. Get a free key at [calmido.com/nl-en/developers](https://www.calmido.com/nl-en/developers). A key is for
   one installation: keep it on your PBX.
2. Copy [`source-Calmido.module`](source-Calmido.module) into the `sources` directory of the Superfecta
   module, usually `/var/www/html/admin/modules/superfecta/sources/`, and make it readable by the web user.
3. In FreePBX: **Admin → Caller ID Superfecta**, open a scheme, enable **Calmido**, paste the key.
   Set **Default_Country** if your national numbers are Belgian or Luxembourgish.
4. Put **Calmido** in the right place in the list. Superfecta stops at the first source that returns a name, so
   a source above Calmido that knows the number wins. Put it **below your own phonebook**, so that known
   contacts are never sent to us, and **above `Superfecta_Cache` and `Trunk_Provided`**.

The PHP `curl` extension is needed; Superfecta needs it already.

## Settings

| Setting | Default | |
|---|---|---|
| `Calmido_Key` | | Your API key. Without it the source does nothing |
| `Default_Country` | `NL` | Country for a number in national format (`NL`, `BE`, `LU`). A number with a country code ignores it |
| `Spam_Label` | `Suspicious (Calmido)` | The text for a suspicious number. Keep `Calmido` in it: the terms ask you to name the source |
| `Spoofed_Label` | `Attention (Calmido)` | The text for a spoofed number. Keep `Calmido` in it |

Superfecta puts its own **SPAM Text** (default `SPAM`) in front of a call marked as spam, so the display shows
`SPAM Suspicious (Calmido)`. Leave **SPAM Text Substituted** off: it replaces the whole label, and with it the
name Calmido.

The request waits at most 3 seconds, whatever curl timeout the scheme has, because Superfecta does not pass
that on to its sources. A refused or failed request returns nothing.

## Blocking calls

Superfecta's **spam interceptor** (off by default) sends a call elsewhere once its spam score reaches a
threshold (default 3). Calmido adds 1 point for a suspicious number, whatever the number of reports, so it does
not reach that threshold alone. If you lower the threshold to 1, our verdict alone diverts the call. The
[API terms](../../terms/api-terms.md) (art. 5) do not allow a verdict as the sole basis for a decision that
significantly affects a person, and a number can be spoofed. Judge that for your own use first; sending the
call to voicemail is milder than hanging up.

## Using it within the terms

- **Limits.** The free key allows 100 distinct numbers a day and 60 requests a minute. A repeat call from
  a number already looked up today does not count again. A busy PBX can reach the cap; the source then
  returns nothing until midnight UTC.
- **Attribution.** A caller ID name is a short string that cannot carry the number's Calmido page
  (`page_url`), so naming Calmido in the label is enough (terms, art. 5). The module writes `page_url` to
  Superfecta's debug output next to the verdict.
- **Tell your users first.** Before the people who answer these phones start seeing the labels, tell them,
  for example in your own documentation or onboarding, that the label comes from Calmido and that they can
  look up the number on calmido.com to see the evidence or dispute the verdict (art. 5).
- **Caching.** The terms allow keeping an answer for at most 24 hours. The module keeps its label out of
  `Superfecta_Cache`, which stores a name for 120 days by default. If you cache caller ID names anywhere else,
  keep that at 24 hours or less.
- **Call history.** The label may stay in the record of that call: the CDR (`clid`) and the call list on the
  handset, for as long as you keep them (art. 6). It shows what was displayed then; a later call asks again. Do
  not collect, analyse or export the labels from the CDR as such. If someone asks you to remove a label from
  your call history, you handle that yourself: our corrections do not reach it (art. 7).
- **Your users.** Say in your own privacy notice that you use Calmido for caller information
  (terms, art. 7).

## Status

Checked with the code of Superfecta 17.0 and a stand-in for the API: the verdicts, the number formats, the
cache, the source order and a timeout. Run against the live API on 17 December 2026 (PHP 8.3, with a stand-in
for Superfecta's base class): `suspicious`, `spoofed` and the other verdicts, NL/BE/LU numbers in every format,
foreign numbers and extensions skipped, an invalid or missing key. **Not yet run on a live FreePBX.**
If you try it, please [open an issue](https://github.com/Calmido/phone-number-lookup-api/issues) (without phone
numbers) and say what version of FreePBX and Superfecta you have.

MIT licence, like the rest of this repository. The data the API returns is governed by the API terms.
