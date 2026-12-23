# Changelog

Changes to the Calmido Phone Number Lookup API that you can see from the outside. Newest first. Each dated
entry is also a [GitHub release](https://github.com/Calmido/phone-number-lookup-api/releases), tagged with
its date, so that *Watch → Custom → Releases* tells you when the API changes.

## 2026-12-21

- [API terms](terms/api-terms.md) version 1.2, in force on 21 December 2026. Art. 5 adds an exception for lookups with a key:
  where a display cannot carry the `page_url`, such as the caller ID name on a desk phone, naming Calmido is enough, if you
  explain beforehand where the label comes from. Art. 6 adds that a label shown with a call may stay in the record the phone
  system keeps of that call. Art. 7.2 adds that you handle a request to remove a label from your own call history yourself.
  Version 1.1 stays in [terms/api-terms-1.1.md](terms/api-terms-1.1.md).

## 2026-12-10

- The MCP endpoint without a key is capped at 50 distinct numbers per caller per day (the day ends at
  midnight in Amsterdam). A number already looked up that day does not count again. Past the cap the MCP tool
  returns an error that says when it resets; a free key lifts the cap.
- `last_reported_on` only moves for a real report. A block, a contact save or an invite no longer changes it,
  and a number with only those has `null`. Fixed in api-service 3.8.19.
- For a number with reports but no verdict, `summary` says so ("This number was reported 218 times, without a
  verdict on the call yet.") instead of "218 people reported this number".
- `verdict` has an eighth value, `spoofed`: the number is a business's own, and scammers often show it while
  pretending to be that business (a bank, for example). Calmido sets it; it is not read from the reports,
  which are about the scammers. The API has returned it since 1 December 2026; the spec and README now
  name it. Treat a verdict you do not know as `neutral`.
- A business that Calmido does not rate, such as our own test-call number, answers `business` with
  `report_count` 0: its reports are kept but not counted. Since api-service v3.8.18 (7 December 2026).
- OpenAPI `info.version` 1.2.0.

## 2026-12-07

- [API terms](terms/api-terms.md) version 1.1, in force on 14 December 2026. Art. 7.1 adds that everyone with access to the systems that see a looked-up number
  has signed a confidentiality undertaking, and that you may check us once a year, and after a breach, by a
  written questionnaire. Art. 8 adds that the verdict `spoofed` is set by Calmido, not read from the reports.
  Version 1.0 stays in [terms/api-terms-1.0.md](terms/api-terms-1.0.md).

## 2026-11-29

- Every REST error carries a `message` next to its `error` code: a sentence for the developer, which may
  be reworded. A body that is not a JSON object is now `invalid_request` (400) instead of
  `invalid_number`. A 429 says whether the per-minute limit or the daily cap refused.
- The answer carries `last_reported_on`: when the newest community report was made, in milliseconds since
  the Unix epoch (UTC), or `null`. This
  is a new field, which per the API terms (art. 9) needs no notice, and it is also in the MCP result.
- OpenAPI `info.version` 1.1.0.

## 2026-11-29

- Python client on PyPI: `pip install calmido` ([clients/python](clients/python/)).

## 2026-11-27

- REST endpoint `POST https://api.calmido.com/developer/v1/lookup` with a free key from
  [calmido.com/nl-en/developers](https://www.calmido.com/nl-en/developers), and
  `GET /developer/v1/partner/usage`. Contract in [openapi.yaml](openapi.yaml); examples in
  [examples/](examples/).

## 2026-11-25

- [API terms](terms/api-terms.md) version 1.0 published, in force on 25 November 2026. Art. 5 states that a business name is shown only with its source information.

## 2026-10-16

- `page_url` follows the requested `language` where the number's market has a page in it (`nl-en`,
  `be-fr`, …); otherwise the market's main language.
- Listed in the Claude connectors directory.

## 2026-10-15

- Listed in the MCP Registry as `com.calmido/phone-number-lookup`.
- [calmido.com/nl-en/developers](https://www.calmido.com/nl-en/developers) became the developer hub,
  with the accepted number formats, an example answer and the meaning of each verdict.

## 2026-09-17

- Listed in the ChatGPT apps directory.

## 2026-09-08

- `lookup_phone_number` 1.0.0 on the MCP endpoint `https://www.calmido.com/api/mcp`.
