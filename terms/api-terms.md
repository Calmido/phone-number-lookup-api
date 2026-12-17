# Calmido API Terms

| | |
|---|---|
| **Version** | 1.2 |
| **In force** | Draft, not in force. Version [1.1](api-terms-1.1.md) applies |

## 1. Who we are

The Calmido API is provided by **Calmido B.V.**, a private limited company registered with the Dutch
Chamber of Commerce under number **96388455**, Amsterdam ("Calmido", "we", "us"). You ("you", "the customer")
are the party that uses the API.

## 2. What these terms cover

These terms apply to **all** access to the Calmido API: the REST endpoints under
`api.calmido.com/developer/v1/*` and the MCP endpoint at `www.calmido.com/api/mcp`, with or without a key.
They do not apply to ordinary use of the website, which falls under our general terms. Our privacy
statement applies to both.

You accept these terms:

- **Without a key** (the MCP endpoint): by using it.
- **With a free key**: by requesting it. The form links to these terms, and the e-mail that delivers the key
  links to them again.

## 3. Access and limits

| Access | Endpoint | Limit | Attribution |
|---|---|---|---|
| **MCP, no key** | The MCP endpoint | Per address, as on the developer page | Link to the number page |
| **Free key** | Lookup endpoint | Distinct numbers per day, on your key | Calmido and the number page link (exception: art. 5) |

Current limits are on the developer page.

**Limits count distinct numbers per day**, not requests. Asking for the same number twice counts once.
We may adjust limits.

## 4. Your key

- **Keep it secret.** Not in client-side code, a public repository or an app you ship to end users.
- **Traffic under your key is yours**, also if someone else uses it. Rotate it in your account if you
  suspect a leak.
- **We show a key once** and store only a hash.
- We may revoke a key under art. 10.

## 5. What you may and may not do

While you use the API, you get a **non-exclusive, non-transferable and revocable** right to request the data
and use it in your own product or service **for the purposes below**.

**Permitted purposes.** Warning a person about an incoming or missed call; showing who is calling, or which
business uses a number; deciding how to route or screen a call; answering a person who asks about a number.

**Not permitted:**

- **Extraction.** Looking up numbers no user of yours asked about or was called by: walking number ranges,
  enumerating, or rebuilding (part of) the directory, whatever the volume. One lookup is one number.
- **Profiling people.** Building a profile of a person, or combining our data with other data to identify or
  learn about the holder of a number.
- **Screening.** Using the data to assess anyone for credit, housing, employment, insurance or any comparable
  decision.
- **Decisions without a person.** Using a verdict as the sole basis for an automated decision about a natural
  person that has legal effects for, or similarly significantly affects, that person (GDPR art. 22). Showing a
  verdict or a warning to a person who then decides is not such a decision. Automatically blocking, rejecting
  or silencing a call, or refusing someone a service, can be, depending on what it means for the person
  concerned. Routing or screening a call is a permitted purpose, within this limit. You are responsible for
  judging your own use and for any lawful basis and safeguards it needs; these terms do not decide in advance
  whether a particular use falls under art. 22.
- **Resale.** Selling, licensing or offering the data as your own dataset, feed or API. A product that runs on
  the data is fine; the data itself is not for sale.
- **Circumventing limits.** Several keys or accounts, shared keys, or working around the caps.
- **Misrepresentation.** Presenting a verdict as a fact about a person, or as coming from or endorsed by an
  operator or authority. A verdict describes the calls people reported; numbers are spoofed and reassigned.
- Anything unlawful, or harmful to the service or its users.

**Attribution.** Wherever your users see a verdict, name Calmido as the source and link to the number's
Calmido page, using the `page_url` from the answer: it holds the evidence and the way to dispute it. Do not
rewrite it, shorten it or route it through your own domain or a link shortener. Linking to another language
version of the same page is fine. This applies with or without a key.

**Displays that cannot show a link.** Sometimes the display, or the way the label reaches it, cannot carry the
`page_url`, such as the caller ID name on a desk phone. There, naming Calmido next to the verdict is enough.
This applies only to lookups with a key. Before people start using such a display, tell them, for example in
your documentation or onboarding, that the label comes from Calmido and that they can look up the number on
calmido.com to see the evidence or dispute the verdict.

**Business names.** The `business` field carries a name and, for each source, its name, a link to the source
record or, where the source has none, to its catalogue entry, and its licence where it has one (`sources[]`). You may show the business name to others only together
with that source information as we supply it, and you must follow the licence of that source, for example the
attribution OpenStreetMap's ODbL asks for. You may not present the name without its source, or as your own data.

## 6. Caching, storage and deletion

- **Keep an answer for at most 24 hours.** Then ask again. A verdict that was corrected, suppressed or
  erased must leave your product within a day; the 24 hours is how it does.
- **Do not build a history** from our answers: no archive of verdicts or report counts per number, no
  dataset of what you looked up.
- **Call history.** A label that was shown with a call may stay in the record the phone or phone system keeps
  of that call, for as long as you keep that record. This does not cover a list or store you build from our
  answers. The label shows what was displayed at the time, not a current verdict: for a later call, ask again.
  Do not use the call history to collect, analyse or export the labels as such. This is the only exception to
  the 24 hours, the ban on a history and the 14 days below.
- **When you stop using the API or your key is revoked**, delete everything you obtained through the API
  within 14 days, including caches, copies and exports, and confirm it in writing on request.

## 7. Personal data

Two kinds of personal data cross the API, in opposite directions, and the roles differ.

### 7.1 The number you send us

The numbers you look up are often your own users' call data. For those, **Calmido processes on your
behalf, as your processor** (GDPR art. 28), and this article is the processing agreement:

- **Purpose:** we use the number only to answer that request. We do not store it, we do not count it
  towards any verdict or list, and we do not use it for anything else.
- **Duration:** the time it takes to answer. Your daily limit needs us to recognise a number we have already
  counted today. For that we keep a fingerprint of the number, not the number: a keyed hash made with a
  random key that exists only in memory. The key and the fingerprints are dropped at midnight UTC, or
  earlier when the service restarts or your key has been idle for a while. Without the key, a fingerprint
  cannot be matched to a number. We do not cache answers.
- **Confidentiality and security:** only the systems that answer the request see the number. Only the
  people who run the service have access to those systems, and each of them has signed a confidentiality
  undertaking. Anyone who gets access later signs one first. The measures are those in our privacy
  statement.
- **Sub-processors:** for the REST endpoints, only our hosting provider (Germany): `api.calmido.com` runs
  on our own servers, with no proxy or security service in front of it. For the MCP endpoint, also the
  security service in front of `www.calmido.com`. Both are named on our list of recipients. We tell you
  before we add one, and you may object.
- **Assistance:** we help you answer requests from people whose number you sent us, and with your own
  data protection impact assessment where it concerns this processing.
- **Checks:** once a year, and after a breach, you may check that we keep to this article. We answer a
  written questionnaire and give you the information you need. We do not allow an inspection on our
  premises or in our systems, because nothing is stored there that you could inspect: the answer to each
  request is built and dropped.
- **Breaches:** we tell you without undue delay after becoming aware of a breach affecting numbers you
  sent.
- **End:** there is nothing to return or delete, because nothing is kept. On request we confirm this in
  writing and give you the information you need to check it.

### 7.2 Our answer

For the directory, Calmido decides on its own the purposes and essential means of compiling, keeping and
making available its directory: the sources, how a verdict is calculated, and what an answer contains. For
that, Calmido is an independent controller. For your decision to ask for personal data through the API, and
for what you do with the answer in your own product or service, **you are an independent controller**, and
you decide and record your own lawful basis. Neither of us is a joint controller of the other's processing
only because one of us uses or provides the API. This does not rule out joint controllership under GDPR
art. 26 where we actually decide together on the purposes and means of a specific processing.

**What you take on**, as the recipient of personal data:

- Use it only for the permitted purposes in art. 5, and have your own lawful basis for doing so.
- Tell your users in your own privacy notice that you use Calmido for caller information.
- Keep the attribution link, or the name Calmido and the explanation where art. 5 allows no link: it is how
  the person who sees a verdict can check where it comes from, see the evidence and dispute it.
- **Pass objections on.** If someone asks you to correct or remove a verdict, or objects to it, refer them
  to Calmido (the link on the number page, or support@calmido.com). We handle it, free, and the 24-hour cache
  carries the outcome to you. That cache does not reach a label in your call history (art. 6). If someone asks
  you to remove it there, you handle that request yourself.
- Secure what you hold, and tell us without delay if API data you hold is breached.

**Where you are.** A key is only for customers established in the **European Economic Area** (the EU plus
Iceland, Liechtenstein and Norway). We do not issue keys to customers established elsewhere.

**What we keep about you.** Your e-mail address, the site or repository you gave, your limits, and per day
the count of distinct numbers your key looked up. **We do not record which numbers you looked up**
(art. 7.1).
Access logs are kept 30 days. See the privacy statement.

**What we e-mail you.** Only messages the service needs: your key, a limit reached, changes to the API or
these terms and security notices. You receive these as long as you have a key. We do not send marketing
e-mail.

## 8. The data

The directory is built from community reports and public sources. Reports are counts and categories, never
free text. A verdict is a statistical reading of reported calls, with the uncertainty that comes with it. It
describes reports about calls from a telephone number. The one exception is the verdict `spoofed`, which we set
ourselves: it marks the own number of a business that scammers often pretend to be, such as a bank, and the
reports on that number are about the scammers, not the business. A verdict is not a finding that the holder
of the number committed an offence or acted unlawfully, and it is not proof of what any person did. It can be
wrong, and numbers are spoofed and reassigned. The API is provided **as is**, without a warranty that
the data is accurate, complete or fit for your purpose. Build that into your product: show it as a report,
not a fact, and link to the evidence.

**No verdict is for sale.** No payment changes a verdict, removes a report or hides a page.
Disputing is free for everyone.

## 9. Availability, support and changes

- **Availability:** we aim for the API to be available at all times, but we give **no availability
  guarantee**. Live status: status.calmido.com.
- **Support:** by e-mail at support@calmido.com, on a best-effort basis, with no guaranteed response time.
- **Breaking changes** are announced in the changelog and by e-mail to key holders before they apply. New
  fields and better coverage roll out without notice.
- **Beta features** are opt-in per feature and may change without notice.

## 10. Suspension and termination

We may suspend access immediately where that is needed to deal with a security threat, misuse of the API
(art. 5 in particular), unlawful use, or a real risk to the service or its users. For misuse under art. 5
and for unlawful use, we may also end access immediately. For any other breach of
these terms we warn you first and give you a reasonable time to put it right before we suspend or end access.
We keep a suspension to what is needed and restore access when its reason no longer applies. You can stop
using the API at any time. Art. 6 applies afterwards.

## 11. Liability

Our liability is excluded as far as the law allows. We are not liable for indirect damage, including loss of
profit, reputational damage, or damage to your customers from a verdict that was wrong, outdated or
unavailable. These limits do not apply to intent or deliberate recklessness.

## 12. Who may use the API

The MCP endpoint and the free key are open to anyone, including individuals who build something for
themselves, such as spam filtering at home.

If you use the API as a consumer, mandatory consumer protection law applies to all of these terms, and
nothing in them takes away rights the law gives you. A provision that cannot be enforced against a consumer
does not affect the rest of the terms.

## 13. Your obligations towards us, if a verdict is challenged through you

If a person or authority contacts you about a verdict you showed, tell us, and give us what we need to
handle it. Do not settle it yourself by changing what the verdict says.

## 14. Changes to these terms

We may change these terms. Key holders hear of a change by e-mail before it applies. Without a key, the
version on this page at the time of use applies.

## 15. Governing law

Dutch law. Disputes go to the competent court in Amsterdam, unless mandatory law says otherwise.
