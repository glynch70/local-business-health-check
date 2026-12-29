# Local Business Health Check

**Can a customer find you, trust you and book you?**

A free AI skill for local businesses and the people who support them. Give it a business name, a location and a website. You get a short report with evidence, up to three priorities and a way to check each fix.

[See a sample report](examples/mobile-repairs.md) · [Download the ZIP](https://github.com/glynch70/local-business-health-check/archive/refs/heads/main.zip) · [Read the skill](skills/local-business-health-check/SKILL.md)

## What it catches

A fictional mobile bike repairer in Linlithgow has a booking problem. Its website and Instagram both send people to the same missing page. The business owner has already set up a new form.

| Area | Finding | Decision |
| --- | --- | --- |
| Website | Booking button leads to a missing page | Fix the destination |
| Google Business Profile | Hours and service area match the owner’s brief | Keep the home address hidden |
| Local search | Results could not be inspected | Leave visibility unconfirmed |
| Reviews | No sample available | Make no claim about reputation |
| Social media | Instagram repeats the broken link and offers Mondays | Fix the link and correct the hours |

**First move** — update both links together. Check them on a phone, then have the owner verify delivery with an authorised test. Seeing a form open is only half the job.

## Try it

For Codex, extract the ZIP and copy the entire folder inside `skills/` named `local-business-health-check` into your project's `.agents/skills/` folder. Check that `.agents/skills/local-business-health-check/SKILL.md` exists. Restart Codex if the skill does not appear.

For a quick chat trial, attach the [instructions](skills/local-business-health-check/SKILL.md) and [field checks](skills/local-business-health-check/references/field-checks.md) with the prompt below. Replace the bracketed text.

> Use $local-business-health-check for [business] in [town or service area]. Start at [website]. I want more [calls, enquiries, bookings or visits]. Check what a customer can actually see. Show the evidence, the first fix and how I’ll know it worked. Leave everything unchanged.

Live checks need web access. With no browsing, provide redacted screenshots or notes. To practise without a real business, use the [fictional brief](examples/brief.md). The report distinguishes gaps in evidence from observed problems. Search position varies by location and context.

## Run it again

> Compare the last two complete 28-day periods for the same branch. Use my redacted figures and previous report. Check whether the original problems are fixed. Separate clicks, confirmed enquiries and bookings. Tell me where the data is too thin to draw a conclusion.

Keep an eye on bank holidays, seasonal demand and changes in tracking. A rise in clicks alone cannot tell you whether more customers booked.

## Optional offline report tool

The [Python helper](skills/local-business-health-check/scripts/report.py) turns structured notes into a Markdown report. It checks dates, area coverage, action count and source IDs. It does not browse, verify claims or remove personal data. No paid API or extra Python packages are required.

From the repository root with Python 3.9 or newer, run the example and tests.

```sh
python3 skills/local-business-health-check/scripts/report.py examples/mobile-repairs.json -o my-report.md
python3 -m unittest discover -s tests -v
```

Use a new output filename each time. See the [input guide](skills/local-business-health-check/references/report-format.md) and [example JSON](examples/mobile-repairs.json).

## Privacy and contributions

The skill asks the assistant to inspect evidence only. It does not authorise edits, calls, messages or form submissions. Your AI provider receives what you submit in chat. Remove private information before using the skill or filing an issue.

Try the [peer review exercises](REVIEW.md) and [report a problem](https://github.com/glynch70/local-business-health-check/issues/new) with a fictional example and the expected and actual result.

Created by [Garry Lynch](https://github.com/glynch70) of [Bear Media](https://bear-media.com) in West Lothian, Scotland. [MIT licence](LICENSE).

More free tools · [Before You Quote](https://github.com/glynch70/before-you-quote) · [Creative Business Skills](https://github.com/glynch70/creative-business-skills)
