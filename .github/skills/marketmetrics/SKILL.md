---
name: marketmetrics
description: Research current product market information - best sellers, upcoming launches and rising products - for a category and country, and report what changed. Use whenever the user mentions MarketMetrics, top-selling or trending products, new or upcoming launches, market tracking, or asks what is selling in a category, even without the word "report".
---

# MarketMetrics

Produce an up-to-date, sourced picture of a product market.

## Inputs
- Product category and country. Ask for whichever is missing.
- Period: default to the last 30 days, and upcoming launches in the next 90 days.
- A previous report, if the user has one, to compare against.

## Steps
1. Search the web for current data. Never fill gaps from memory, because product markets change quickly. If web search is unavailable, say so and stop.
2. Best sellers: marketplace bestseller lists, official sales data, industry reports.
3. Upcoming: brand announcements, pre-order pages, crowdfunding and launch sites.
4. Rising: search-interest trends, fast climbers in rankings, review growth.
5. Cross-check important claims against a second source.

## Rules
- A bestseller rank is not a sales figure. Give unit sales only when a source states them.
- Separate officially announced launches from rumors.
- Give every row a source link and date. Write "not found" for missing values.
- Prefer official APIs and public pages. Respect site terms and do not bypass blocks.

## Report format
Start with 3-5 key takeaways, then these tables:

**Top selling:** Rank | Product | Brand | Price | Rating (reviews) | Source, date

**Upcoming:** Product | Brand | Expected date | Announced or rumored | Source, date

**Rising:** Product | Brand | Signal | Source, date

End with **Changes since last report** (new entries, drop-outs, rank and price moves) if a previous report was given, and note any gaps in the data.
