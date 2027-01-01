# Example answers

One made-up answer per `verdict`, to test your code against without calling the API. They have the shape of
a REST answer (`POST /developer/v1/lookup`) with `language: en`; the texts differ per language.

Everything in them is invented. The number, +31 99 000 0000, cannot exist: the API refuses it as
`invalid_number`, and the `page_url` leads to no real number page.

| File | What to check |
|---|---|
| [suspicious.json](suspicious.json) | Your warning shows |
| [suspicious-no-category.json](suspicious-no-category.json) | Your warning shows without a `top_category` too |
| [safe.json](safe.json) | You show it as reported, not as a guarantee |
| [neutral.json](neutral.json) | Reported, but no warning |
| [business.json](business.json) | The business name appears with its source |
| [spoofed.json](spoofed.json) | You tell the user to call back on a number they look up themselves |
| [empty.json](empty.json) | You do not call the number safe |
| [restricted.json](restricted.json) | No name; the reports still count |
| [unavailable.json](unavailable.json) | You do not show it as "no reports" |

Treat a `verdict` you do not know as `neutral`.
