---
frontmatter_id: account-engagement-score-trend
slash_command: /account-engagement-score-trend
description: 'Emails a weekly digest that scores each account''s engagement from its active users and click volume: the top
  accounts, sharp drops, fast growers and single-threaded accounts.'
author:
  name: Intempt
  last_name: Technologies
  company: Intempt
  org_name: intempt
classification:
  industry:
  - industry-agnostic
portable:
  summary: A weekly email that scores each account's engagement from active users and clicks, and flags drops, growth and
    single-threaded accounts.
  parameters:
  - name: score_user_weight
    type: number
    label: Points per active user
    default: 5
    required: false
  - name: score_activity_weight
    type: number
    label: Points per click
    default: 0.1
    required: false
  - name: comparison_window
    type: duration
    label: Recent window scored
    default: 4 w
    required: false
  - name: baseline_window
    type: duration
    label: Earlier window it is compared with
    default: 8 w
    required: false
  - name: drop_threshold
    type: number
    label: Score drop that flags an account (%)
    default: 30
    required: false
  - name: growth_threshold
    type: number
    label: Score growth that flags an account (%)
    default: 50
    required: false
  - name: highlight_count
    type: number
    label: Accounts listed per figure
    default: 5
    required: false
  - name: digest_recipients
    type: string
    label: Email addresses that get the digest
    required: true
  requirements:
  - slot: session_start_event
    kind: event
    meaning: A user started a session in the product
  - slot: click_event
    kind: event
    meaning: A user clicked on an element in the product
  steps:
  - id: s1
    builds: automation
    uses:
    - session_start_event
    - click_event
    - score_user_weight
    - score_activity_weight
    - comparison_window
    - baseline_window
    - drop_threshold
    - growth_threshold
    - highlight_count
    - digest_recipients
    instruction: 'Build an automation that runs every Monday at 08:00 on a schedule. Each run an analysis works out a weekly
      score per account from its users'' events: the number of its users who did {session_start_event} that week times {score_user_weight},
      plus the number of their {click_event} events that week times {score_activity_weight}. The score of a period is the
      average of its weekly scores. It writes plain-text lines, each with its window: the {highlight_count} accounts with
      the highest score over the last {comparison_window}; how many accounts scored more than {drop_threshold}% lower over
      the last {comparison_window} than over the {baseline_window} before; how many scored more than {growth_threshold}% higher
      on that comparison; how many had fewer users per week doing {session_start_event} on that comparison while their {click_event}
      events per week changed less than 10%, called single-threaded accounts. Each count names its {highlight_count} largest
      changes. Then it emails these lines to {digest_recipients}. The score is in the email only, not saved on the accounts.
      Nothing else is sent.'
---

# Account engagement score trend

Slash command: /account-engagement-score-trend

## Step 1: Email the weekly engagement digest

Build an automation that runs every Monday at 08:00 on a schedule. Each run an analysis works out a weekly score per account from its users' events: the number of its users who did session start event that week times 5, plus the number of their click event events that week times 0.1. The score of a period is the average of its weekly scores. It writes plain-text lines, each with its window: the 5 accounts with the highest score over the last 4 w; how many accounts scored more than 30% lower over the last 4 w than over the 8 w before; how many scored more than 50% higher on that comparison; how many had fewer users per week doing session start event on that comparison while their click event events per week changed less than 10%, called single-threaded accounts. Each count names its 5 largest changes. Then it emails these lines to the email addresses that get the digest. The score is in the email only, not saved on the accounts. Nothing else is sent.
