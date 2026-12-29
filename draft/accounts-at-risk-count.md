---
frontmatter_id: accounts-at-risk-count
slash_command: /accounts-at-risk-count
description: Emails a weekly count of the accounts whose product use is falling, whose most active user went quiet or who
  raised a high-priority ticket, with the revenue behind them.
author:
  name: Intempt
  last_name: Technologies
  company: Intempt
  org_name: intempt
classification:
  industry:
  - industry-agnostic
portable:
  summary: A weekly email with the number of accounts at risk, the accounts to watch and the subscription revenue at risk.
  parameters:
  - name: trailingWindow
    type: duration
    label: Recent window compared
    default: 4 w
    required: false
  - name: baselineWindow
    type: duration
    label: Earlier window it is compared with
    default: 8 w
    required: false
  - name: distinctUserDropThreshold
    type: number
    label: Drop in active users that makes an account at risk (%)
    default: 30
    required: false
  - name: earlyWarningDropThreshold
    type: number
    label: Drop in active users that puts an account on the watch list (%)
    default: 10
    required: false
  - name: championInactivityWindow
    type: duration
    label: Days the most active user has been silent
    default: 14 d
    required: false
  - name: ticketLookback
    type: duration
    label: High-priority ticket lookback
    default: 30 d
    required: false
  - name: topAccountCount
    type: number
    label: At-risk accounts listed in the digest
    default: 5
    required: false
  - name: digest_recipients
    type: string
    label: Email addresses that get the weekly digest
    required: true
  requirements:
  - slot: session_start
    kind: event
    meaning: A user started a session in the product
  - slot: ticket_created
    kind: event
    meaning: A customer created a support ticket
    properties:
    - name: priority
      type: string
      meaning: Priority level of the ticket (e.g. P1-P4 or High/Medium/Low)
      optional: false
  - slot: subscription_started
    kind: event
    meaning: A customer started or renewed a paid subscription
    properties:
    - name: amount
      type: number
      meaning: Subscription amount
      optional: false
  - slot: account_tier
    kind: attribute
    meaning: Account tier such as Enterprise, Mid-Market or SMB
    optional: true
  steps:
  - id: s1
    builds: automation
    uses:
    - session_start
    - ticket_created
    - subscription_started
    - account_tier
    - trailingWindow
    - baselineWindow
    - distinctUserDropThreshold
    - earlyWarningDropThreshold
    - championInactivityWindow
    - ticketLookback
    - topAccountCount
    - digest_recipients
    instruction: 'Build an automation that runs every Monday at 08:00 on a schedule. Each run an analysis reads the events
      of each account''s users. An account is at risk when any one is true: (a) its average number of users per week doing
      {session_start} in the last {trailingWindow} is at least {distinctUserDropThreshold}% lower than in the {baselineWindow}
      before; (b) its user with the most {session_start} events in the last 30 days did none in the last {championInactivityWindow};
      (c) one of its users did {ticket_created} with {ticket_created.priority} equal to P1 or High in the last {ticketLookback}.
      It writes plain-text lines, each with its window: how many accounts are at risk now, and by the same rule 7 days ago;
      how many others fell between {earlyWarningDropThreshold}% and {distinctUserDropThreshold}% on (a), called accounts to
      watch; the revenue at risk, the sum of each at-risk account''s latest {subscription_started.amount}; the {topAccountCount}
      at-risk accounts with the highest amount, by name with the reason; the counts by {account_tier} when it is set. Then
      it emails these lines to {digest_recipients}. Nothing else is sent.'
---

# Accounts at risk

Slash command: /accounts-at-risk-count

## Step 1: Email the weekly at-risk digest

Build an automation that runs every Monday at 08:00 on a schedule. Each run an analysis reads the events of each account's users. An account is at risk when any one is true: (a) its average number of users per week doing session start in the last 4 w is at least 30% lower than in the 8 w before; (b) its user with the most session start events in the last 30 days did none in the last 14 d; (c) one of its users did ticket created with priority equal to P1 or High in the last 30 d. It writes plain-text lines, each with its window: how many accounts are at risk now, and by the same rule 7 days ago; how many others fell between 10% and 30% on (a), called accounts to watch; the revenue at risk, the sum of each at-risk account's latest amount; the 5 at-risk accounts with the highest amount, by name with the reason; the counts by account tier when it is set. Then it emails these lines to the email addresses that get the weekly digest. Nothing else is sent.
