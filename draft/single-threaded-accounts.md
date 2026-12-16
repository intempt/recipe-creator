---
frontmatter_id: single-threaded-accounts
description: "Enterprise accounts where nobody has logged in for a month, the highest-stakes version of a churn signal, checked in on personally and flagged to the key accounts team."
author:
  name: Intempt
  last_name: Technologies
  company: Intempt
  org_name: intempt
---
# Single-threaded enterprise accounts going quiet

## Step 1: Build the quiet-enterprise list

Build a segment of accounts named "Enterprise Accounts Going Quiet". An account is in the segment only when all of these are true: its account employees is 1000 or more, and the users in the account together did not do session start in the last 30 days.

## Step 2: Draft a personal check-in

For each account in "Enterprise Accounts Going Quiet", write a plain-text email as a personal note from their account manager. Ask how things are going and offer a quick call. Use exactly 3 sentences, a warm and personal tone, no product pitch, and no discount language. Take names and addresses from the member list in the result of the step that built the list (at most 20, then how many more); never write a placeholder or ask the reader to paste anything in. The plain-text email is plain text only: no HTML tags, no markup and no unsubscribe line.

## Step 3: Alert the key accounts team

Write it for the key accounts team channel in the Slack workspace with the key accounts team channel. For each account in "Enterprise Accounts Going Quiet", name the account and its employee count so the team can prioritize outreach before it becomes a renewal problem. Take names and addresses from the member list in the result of the step that built the list (at most 20, then how many more); never write a placeholder or ask the reader to paste anything in.

## Step 4: Check in and alert when an account goes quiet

Build an automation that runs when an account enters the segment "Enterprise Accounts Going Quiet" built in Step 1. Each run sends the plain-text check-in email drafted in Step 2 to the account's contacts, and posts the Slack alert written in Step 3 to the key accounts team channel. Save it as a draft that is not started; it starts only after it is approved.
