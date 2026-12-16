---
frontmatter_id: feature-discovery-for-paid-users
slash_command: /feature-discovery-for-paid-users
description: Finds paying customers who have never opened the feature most paying customers use, and emails them three deep-link
  nudges about it, two weeks apart.
author:
  name: Intempt
  last_name: Technologies
  company: Intempt
  org_name: intempt
classification:
  industry:
  - saas-b2b-tech
portable:
  summary: Shows paying customers the feature most paying customers use that they have never opened, with three deep-link email
    nudges two weeks apart, and emails a weekly adoption digest.
  parameters:
  - name: untouched_lookback
    type: duration
    label: Feature usage lookback window
    default: 90 d
    required: false
  - name: min_subscription_age
    type: duration
    label: Minimum subscription age
    default: 30 d
    required: false
  - name: min_sessions
    type: number
    label: Minimum sessions in recent window
    default: 2
    required: false
  - name: session_window
    type: duration
    label: Recent session window
    default: 14 d
    required: false
  - name: nudge_cooldown
    type: duration
    label: Cooldown after a feature-discovery series
    default: 30 d
    required: false
  - name: touch_interval
    type: duration
    label: Days between nudges
    default: 14 d
    required: false
  - name: nudge_tone
    type: enum
    label: Email tone
    default: helpful
    required: false
    options:
    - helpful
    - friendly
    - direct
  - name: digest_recipients
    type: string
    label: Email addresses that get the digest
    required: true
  requirements:
  - slot: plan
    kind: attribute
    meaning: The user's plan; a value that is not free or trial means a paying customer
  - slot: subscription_start
    kind: attribute
    meaning: Date the user's paid subscription started
  - slot: feature_usage_event
    kind: event
    meaning: A customer used a product feature
    properties:
    - name: feature_name
      type: string
      meaning: Name of the feature used
      optional: false
  - slot: session_event
    kind: event
    meaning: A customer started an app session
  - slot: cancel_flow_event
    kind: event
    meaning: A customer opened the cancellation flow
  - slot: feature_catalog
    kind: product_feed
    meaning: Catalog of product features with the plans that include them, a benefit line and a deep link; feature names used
      in rules must be values {feature_usage_event.feature_name} holds in the data.
  steps:
  - id: s1
    builds: segment
    uses:
    - plan
    - subscription_start
    - feature_usage_event
    - feature_catalog
    - session_event
    - cancel_flow_event
    - untouched_lookback
    - min_subscription_age
    - min_sessions
    - session_window
    instruction: 'Build a new segment of users named "Feature discovery audience" around one feature: the feature from {feature_catalog}
      that the most users whose {plan} has a value that is not free or trial used as {feature_usage_event.feature_name} in the
      last {untouched_lookback}, read once from the data. A user is in it when their {plan} has a value that is not free or
      trial, their {subscription_start} is more than {min_subscription_age} ago, they did not do {feature_usage_event} with
      {feature_usage_event.feature_name} equal to that feature in the last {untouched_lookback}, they did {session_event} {min_sessions}
      or more times in the last {session_window}, and they did not do {cancel_flow_event} in the last 30 days.'
  - id: s2
    builds: email
    uses:
    - s1
    - feature_catalog
    - nudge_tone
    dependsOn:
    - s1
    instruction: Write three emails for users in the segment from "Pick who is worth nudging", each introducing the feature
      that segment is built on from a different angle. The subject and first line name that feature and its benefit from {feature_catalog};
      the body gives one short example of the feature at work and one button with the feature's deep link from {feature_catalog}.
      In a {nudge_tone} tone, as a helpful tip, never implying they are not getting value.
  - id: s3
    builds: automation
    uses:
    - s1
    - s2
    - cancel_flow_event
    - touch_interval
    - nudge_cooldown
    dependsOn:
    - s1
    - s2
    instruction: Build an automation triggered when a user enters the segment from "Pick who is worth nudging", at most once
      per {nudge_cooldown}. It sends the first email from "Write the nudges", waits {touch_interval}, sends the second, waits
      {touch_interval}, and sends the third. It stops when the user leaves the segment or does {cancel_flow_event}.
  - id: s4
    builds: automation
    uses:
    - s1
    - s3
    - feature_usage_event
    - digest_recipients
    dependsOn:
    - s1
    - s3
    instruction: 'Build an automation that runs every Monday at 08:00 on a schedule. Each run it analyzes users sent the emails
      by "One feature every two weeks" and writes these figures: nudges sent in the last 7 days; the share who did {feature_usage_event}
      with the feature the segment from "Pick who is worth nudging" is built on as {feature_usage_event.feature_name} within
      14 days of a nudge; how many users are in that segment now. Then it emails these figures as plain-text lines, each with
      its window, to {digest_recipients}. Nothing else is sent.'
---

# Feature discovery for paid users

Slash command: /feature-discovery-for-paid-users

## Step 1: Pick who is worth nudging

Build a new segment of users named "Feature discovery audience" around one feature: the feature from feature catalog that the most users whose plan has a value that is not free or trial used as feature name in the last 90 d, read once from the data. A user is in it when their plan has a value that is not free or trial, their subscription start is more than 30 d ago, they did not do feature usage event with feature name equal to that feature in the last 90 d, they did session event 2 or more times in the last 14 d, and they did not do cancel flow event in the last 30 days.

## Step 2: Write the nudges

Write three emails for users in the segment from "Pick who is worth nudging", each introducing the feature that segment is built on from a different angle. The subject and first line name that feature and its benefit from feature catalog; the body gives one short example of the feature at work and one button with the feature's deep link from feature catalog. In a helpful tone, as a helpful tip, never implying they are not getting value.

## Step 3: One feature every two weeks

Build an automation triggered when a user enters the segment from "Pick who is worth nudging", at most once per 30 d. It sends the first email from "Write the nudges", waits 14 d, sends the second, waits 14 d, and sends the third. It stops when the user leaves the segment or does cancel flow event.

## Step 4: Email the weekly adoption digest

Build an automation that runs every Monday at 08:00 on a schedule. Each run it analyzes users sent the emails by "One feature every two weeks" and writes these figures: nudges sent in the last 7 days; the share who did feature usage event with the feature the segment from "Pick who is worth nudging" is built on as feature name within 14 days of a nudge; how many users are in that segment now. Then it emails these figures as plain-text lines, each with its window, to the email addresses that get the digest. Nothing else is sent.
