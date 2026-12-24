---
frontmatter_id: usage-spike-expansion-play
slash_command: /usage-spike-expansion-play
description: Every week finds the paying accounts outgrowing their plan by usage growth and emails the account team who they
  are, why, and whom to write to, with an email for the champion and one for the budget holder ready to send.
author:
  name: Intempt
  last_name: Technologies
  company: Intempt
  org_name: intempt
classification:
  industry:
  - saas-b2b-tech
portable:
  summary: Finds paying accounts outgrowing their plan every week and emails the account team the reason and the contacts,
    with a champion and a budget holder email ready.
  parameters:
  - name: expansion_score_threshold
    type: number
    label: Expansion score that makes an account expansion-ready (0-100)
    default: 40
    required: false
  - name: usage_growth_window
    type: duration
    label: Recent window for usage growth
    default: 30 d
    required: false
  - name: growth_baseline_window
    type: duration
    label: Earlier window usage growth is compared with
    default: 90 d
    required: false
  - name: deal_lookback
    type: duration
    label: An expansion deal or upgrade in this window keeps the account out
    default: 90 d
    required: false
  - name: buyer_email_delay
    type: duration
    label: Days between the champion email and the budget holder email
    default: 7 d
    required: false
  - name: champion_tone
    type: enum
    label: Tone for champion emails
    default: peer-to-peer enablement
    required: false
    options:
    - peer-to-peer enablement
    - neutral
    - formal
  - name: buyer_tone
    type: enum
    label: Tone for budget holder emails
    default: business-formal, value-substantive
    required: false
    options:
    - business-formal, value-substantive
    - neutral
    - friendly
  - name: alert_recipients
    type: string
    label: Email addresses of the account team that get the alert
    required: true
  requirements:
  - slot: account_plan
    kind: attribute
    meaning: The account's current plan; paying when it has a value that is not free or trial
  - slot: account_usage_event
    kind: event
    meaning: A user at a customer account used the product
    properties:
    - name: feature
      type: string
      meaning: Feature used
      optional: false
    - name: user_id
      type: string
      meaning: Active user identifier
      optional: false
  - slot: expansion_deal
    kind: event
    meaning: An expansion or upgrade deal was opened for an account
  - slot: upgrade_completed
    kind: event
    meaning: An account upgraded its plan
    optional: true
  - slot: champion_user
    kind: attribute
    meaning: True on the user who is the account's most active user (the champion)
  - slot: budget_holder_contact
    kind: attribute
    meaning: True on the user who is the account's economic buyer (admin, manager or finance owner)
  steps:
  - id: s1
    builds: segment
    uses:
    - account_plan
    instruction: Build a new segment of accounts named "Paying Accounts". An account is in it when its {account_plan} has
      a value that is not free or trial.
  - id: s2
    builds: email
    uses:
    - champion_user
    - champion_tone
    instruction: 'Write an email to the champion, the user whose {champion_user} attribute is true, at an account outgrowing
      its plan. Tone: {champion_tone}; the reader should feel recognised, not pitched. Open with the team''s growing use of
      the product, with no figure, say what teams at this stage use next on the higher plan, and end with one link to compare
      plans.'
  - id: s3
    builds: email
    uses:
    - budget_holder_contact
    - buyer_tone
    instruction: 'Write an email to the budget holder, the user whose {budget_holder_contact} attribute is true, at an account
      outgrowing its plan; they often do not use the product day to day. Tone: {buyer_tone}. Say what the team uses the product
      for, with no figure, set out what the higher plan adds and why it pays for a growing team, and end with one call to
      action to book a call with their account manager.'
  - id: s4
    builds: automation
    uses:
    - s1
    - s2
    - s3
    - account_usage_event
    - expansion_deal
    - upgrade_completed
    - champion_user
    - budget_holder_contact
    - expansion_score_threshold
    - usage_growth_window
    - growth_baseline_window
    - deal_lookback
    - buyer_email_delay
    - alert_recipients
    dependsOn:
    - s1
    - s2
    - s3
    instruction: 'Build an automation that runs every Monday at 08:00 on a schedule. Each run an analysis scores each account
      in the segment from "Find the paying accounts" from 0 to 100, the average of: (a) growth in % of distinct {account_usage_event.user_id}
      per day, last {usage_growth_window} against the {growth_baseline_window} before; (b) the same growth of distinct {account_usage_event.feature}
      values per active user per day; (c) the % of its users active in the last {usage_growth_window}. (a) and (b) count from
      0 to 100. It keeps accounts scoring {expansion_score_threshold} or more with no {expansion_deal} or {upgrade_completed}
      in the last {deal_lookback}, and writes per account (at most 20) its name, score, strongest part, champion ({champion_user}
      true) and budget holder ({budget_holder_contact} true). Then it emails these lines to {alert_recipients}, asking them
      to send the email from "Write to the champion" now and the one from "Write to the budget holder" {buyer_email_delay}
      later. Nothing is sent to the accounts, and no email goes out when no account is kept.'
---

# Expansion play on a usage spike

Slash command: /usage-spike-expansion-play

## Step 1: Find the paying accounts

Build a new segment of accounts named "Paying Accounts". An account is in it when its account plan has a value that is not free or trial.

## Step 2: Write to the champion

Write an email to the champion, the user whose champion user attribute is true, at an account outgrowing its plan. Tone: peer-to-peer enablement; the reader should feel recognised, not pitched. Open with the team's growing use of the product, with no figure, say what teams at this stage use next on the higher plan, and end with one link to compare plans.

## Step 3: Write to the budget holder

Write an email to the budget holder, the user whose budget holder contact attribute is true, at an account outgrowing its plan; they often do not use the product day to day. Tone: business-formal, value-substantive. Say what the team uses the product for, with no figure, set out what the higher plan adds and why it pays for a growing team, and end with one call to action to book a call with their account manager.

## Step 4: Tell the account team who is outgrowing the plan

Build an automation that runs every Monday at 08:00 on a schedule. Each run an analysis scores each account in the segment from "Find the paying accounts" from 0 to 100, the average of: (a) growth in % of distinct user id per day, last 30 d against the 90 d before; (b) the same growth of distinct feature values per active user per day; (c) the % of its users active in the last 30 d. (a) and (b) count from 0 to 100. It keeps accounts scoring 40 or more with no expansion deal or upgrade completed in the last 90 d, and writes per account (at most 20) its name, score, strongest part, champion (champion user true) and budget holder (budget holder contact true). Then it emails these lines to the email addresses of the account team that get the alert, asking them to send the email from "Write to the champion" now and the one from "Write to the budget holder" 7 d later. Nothing is sent to the accounts, and no email goes out when no account is kept.
