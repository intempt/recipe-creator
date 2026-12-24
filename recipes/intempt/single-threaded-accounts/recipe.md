---
frontmatter_id: single-threaded-accounts
slash_command: /single-threaded-accounts
description: 'Enterprise accounts where nobody has logged in for a month, the highest-stakes version of a churn signal: a
  personal check-in email ready to send, and a weekly alert to the key accounts team.'
author:
  name: Intempt
  last_name: Technologies
  company: Intempt
  org_name: intempt
classification:
  industry:
  - saas-b2b-tech
portable:
  summary: 'Single-threaded accounts: finds enterprise accounts with no logins for 30 days every week, emails the key accounts
    team, and saves a personal check-in email.'
  parameters:
  - name: employee_threshold
    type: number
    label: Minimum employees for an enterprise account
    default: 1000
    required: false
  - name: quiet_window
    type: duration
    label: Period with no session starts
    default: 30 d
    required: false
  - name: email_sentences
    type: number
    label: Number of sentences in the check-in email
    default: 3
    required: false
  - name: email_tone
    type: enum
    label: Tone of the check-in email
    default: warm and personal
    required: false
    options:
    - warm and personal
    - formal
    - casual
  - name: alert_recipients
    type: string
    label: Email addresses of the key accounts team
    required: true
  requirements:
  - slot: account_employees
    kind: attribute
    meaning: The number of employees at an account
  - slot: session_start
    kind: event
    meaning: A user started a session in the product
  steps:
  - id: s1
    builds: segment
    uses:
    - account_employees
    - employee_threshold
    instruction: Build a segment of accounts named "Enterprise Accounts". An account is in the segment when its {account_employees}
      is {employee_threshold} or more.
  - id: s2
    builds: email_plain
    uses:
    - s1
    - email_sentences
    - email_tone
    dependsOn:
    - s1
    instruction: 'Write one plain-text check-in email from an account manager to a contact at an account in the segment from
      "Build the enterprise list". Greet the contact by first name, ask how things are going and offer a quick call. Use exactly
      {email_sentences} sentences, a {email_tone} tone, no product pitch and no discount language. Plain text only: no HTML
      tags, no markup and no unsubscribe line. Save it; nothing is sent.'
  - id: s3
    builds: automation
    uses:
    - s1
    - s2
    - session_start
    - quiet_window
    - alert_recipients
    dependsOn:
    - s1
    - s2
    instruction: 'Build an automation that runs every Monday at 08:00 on a schedule. Each run an analysis reads the accounts
      in the segment from "Build the enterprise list" and finds the quiet ones: accounts none of whose users did {session_start}
      in the last {quiet_window}. It writes plain-text lines: how many accounts are quiet, then each one''s name, employee
      count and the date of its last {session_start} (at most 20 accounts, then how many more). Then it emails these lines
      to {alert_recipients}, with one line asking the account managers to send their contact the email from "Draft a personal
      check-in". When no account is quiet, no email is sent. Nothing is sent to the accounts.'
---

# Single-threaded enterprise accounts going quiet

Slash command: /single-threaded-accounts

## Step 1: Build the enterprise list

Build a segment of accounts named "Enterprise Accounts". An account is in the segment when its account employees is 1000 or more.

## Step 2: Draft a personal check-in

Write one plain-text check-in email from an account manager to a contact at an account in the segment from "Build the enterprise list". Greet the contact by first name, ask how things are going and offer a quick call. Use exactly 3 sentences, a warm and personal tone, no product pitch and no discount language. Plain text only: no HTML tags, no markup and no unsubscribe line. Save it; nothing is sent.

## Step 3: Alert the key accounts team every week

Build an automation that runs every Monday at 08:00 on a schedule. Each run an analysis reads the accounts in the segment from "Build the enterprise list" and finds the quiet ones: accounts none of whose users did session start in the last 30 d. It writes plain-text lines: how many accounts are quiet, then each one's name, employee count and the date of its last session start (at most 20 accounts, then how many more). Then it emails these lines to the email addresses of the key accounts team, with one line asking the account managers to send their contact the email from "Draft a personal check-in". When no account is quiet, no email is sent. Nothing is sent to the accounts.
