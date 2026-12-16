---
name: client-report
description: Build a visual progress report for one client of the trainer's Agora coaches, from the Agora Fitness for Trainers tools — training adherence, strength trends, nutrition against targets, weight, and what the client discussed with the coach — with a short coach's read on top. Use when a trainer asks for a report, review, summary, recap or check-in prep for a client over a period ("how did Ana do last month", "90-day summary for Ben", "prep me for my check-in with Cara").
---

# Client report

Turns `get_client_activity` into a one-page HTML report the trainer can read before a check-in. The page is a fixed template (`assets/report.html`) that draws every number and chart itself; your part is to fetch the right data and write the coach's read that sits on top.

## 1. Find the client

- If the trainer gave an email, use it.
- Otherwise call `list_clients` with `search` set to the name (add `include_lapsed: true` if nothing comes back). If several people match, ask which one; do not guess.
- If `get_client_activity` answers that the client works with several of the trainer's coaches, ask which coach (or use the one the trainer named) and pass its `gpt_id`.

## 2. Fetch the period

Call `get_client_activity` once:

| The trainer says | Arguments |
|---|---|
| nothing about time | `period: last_30_days` |
| last week / this week | `last_week` / `this_week` |
| last month / this month | `last_month` / `this_month` |
| 2 weeks, 90 days, 3 months | `last_14_days`, `last_90_days` |
| explicit dates | `from`, `to` (YYYY-MM-DD) |

Use `detail: daily` for periods up to about 45 days (the report then shows each session and a calorie bar per day) and `detail: summary` for longer ones.

## 3. Write the coach's read

A small JSON object, in the language the trainer is writing to you in:

```json
{
  "lang": "en",
  "headline": "One sentence: the single most important thing about this period.",
  "summary": "Two to four sentences tying training, nutrition and body together.",
  "wins": ["up to 3 things going well"],
  "concerns": ["up to 3 things to watch"],
  "next_steps": ["up to 3 concrete things for the next check-in"],
  "message_draft": "Optional: a short, warm message the trainer could send the client."
}
```

- `lang` is `en` or `es` and sets the report's labels; use `en` for any other language (your text can still be in that language).
- Every claim must come from the tool result. Quote its numbers as they are; do not recompute them. Start from `highlights`, which already lists what stands out, and connect the dots: e.g. low calories on logged days *and* a muscle-gain goal, or a long training gap that lines up with travel mentioned in `conversations`.
- Read `data_notes` before judging. Few logged food days means little is known about eating, not that the client ate little; say so rather than over-reading 3 days of data.
- Be specific and kind. "31% adherence (4 of 13 sessions)" beats "low adherence". No medical advice: for injuries or pain, suggest the trainer ask about them.
- `message_draft` is written to the client, in the client's language when `profile.language` gives one. Leave out weights and body measurements unless the trainer asked for them, and leave the field out when a message would not help (for example, a lapsed client the trainer only wants to review).
- If the period has almost no data, say so plainly in the headline and keep the lists short or empty.

## 4. Build the page

The template has two placeholders, `__REPORT_DATA__` and `__COACH_NOTES__`, each inside a `<script type="application/json">` element.

- `__REPORT_DATA__` ← the tool's result, exactly as returned (the whole JSON object, not a summary or a subset).
- `__COACH_NOTES__` ← the object from step 3, or `null`.
- In both, write every `</` as `<\/` so text from the data cannot close the script element.
- Change nothing else in the template: its layout, colours and charts are deliberate, and it works offline with no external scripts or fonts.

If you can run code, save the two JSON objects to files and run:

```
python3 scripts/build_report.py data.json notes.json client-report.html
```

which does the substitution and escaping and checks the data is a `get_client_activity` result. Otherwise read `assets/report.html` and do the substitution yourself.

Show the result as an HTML artifact titled with the client's name and the period (for example "Ana Ruiz — Nov 8 to Dec 7"). Where there are no artifacts, save it as `<client-name>-<from>-<to>.html` and give the trainer the path.

## 5. Reply

Below the report, two or three lines in chat: the headline, and the one or two things to raise at the next check-in. Don't repeat the whole report.

The report holds the client's health data (injuries, weight, eating, what they told their coach). If the trainer wants to share it, remind them once that it should only go to the client or people the client agreed to.

## Several clients

Make one report per client, one at a time, each with its own `get_client_activity` call. For a quick overview of everyone, `list_clients` alone is usually enough: answer in chat with a short table instead of this report.
