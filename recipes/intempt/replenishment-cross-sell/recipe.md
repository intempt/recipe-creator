---
frontmatter_id: replenishment-cross-sell
slash_command: /replenishment-cross-sell
description: Reminds customers by email to reorder a consumable product shortly before it usually runs out, and suggests products
  from the catalog that pair with it.
author:
  name: Intempt
  last_name: Technologies
  company: Intempt
  org_name: intempt
classification:
  industry:
  - ecommerce-retail
portable:
  summary: Reminds customers by email to reorder a consumable product before it usually runs out, with products that pair
    with it.
  parameters:
  - name: reorder_window
    type: duration
    label: Days one purchase usually lasts
    default: 30 d
    required: false
  - name: reminder_after
    type: duration
    label: Days after the last purchase the reminder goes (less than the days it lasts)
    default: 25 d
    required: false
  requirements:
  - slot: consumable_purchase
    kind: event
    meaning: A customer purchased a consumable product
    properties:
    - name: product
      type: string
      meaning: The product bought
      optional: false
  - slot: email_channel
    kind: destination
    meaning: Email channel for sending customer messages
    channel: email
  - slot: product_catalog
    kind: product_feed
    meaning: Product catalog with product pages, images and categories
  steps:
  - id: s1
    builds: attribute
    uses:
    - consumable_purchase
    instruction: Create a calculated user attribute named "last_consumable_product". Its value is the last value of {consumable_purchase.product}
      from the user's {consumable_purchase} events.
  - id: s2
    builds: segment
    uses:
    - consumable_purchase
    - reorder_window
    - reminder_after
    instruction: Build a new segment of users named "Due to Reorder". A user is in it when they did {consumable_purchase}
      at least once in the last {reorder_window} and did not do {consumable_purchase} in the last {reminder_after}.
  - id: s3
    builds: email
    uses:
    - s1
    - s2
    - product_catalog
    dependsOn:
    - s1
    - s2
    instruction: Write a reorder reminder email for users in the segment from "Find who is due to reorder". It names the product
      with the last_consumable_product attribute from "Remember what they bought last", says it is likely to run out within
      a few days, and has one button linking to the shop to reorder. Below it, as a cross sell, show two products from {product_catalog}
      that are often bought together with what the reader bought recently, each with image, name and link. If the brand kit
      has no logo, use the brand name as a plain text header.
  - id: s4
    builds: email
    uses:
    - s1
    - s2
    - s3
    dependsOn:
    - s1
    - s2
    - s3
    instruction: Write a short second reorder reminder for the same users in the segment from "Find who is due to reorder".
      It has a different subject and opening line from "Write the reorder reminder", names the same last_consumable_product
      attribute, and has the same one button. No cross sell block. If the brand kit has no logo, use the brand name as a plain
      text header.
  - id: s5
    builds: automation
    uses:
    - s2
    - s3
    - s4
    - consumable_purchase
    - email_channel
    dependsOn:
    - s2
    - s3
    - s4
    instruction: Build an automation triggered when a user enters the segment from "Find who is due to reorder". It sends
      the email from "Write the reorder reminder" through {email_channel} at once. After 3 days, if the user has not done
      {consumable_purchase} since, it sends the email from "Write the reorder follow-up" once. A user can enter again after
      a later purchase.
---

# Replenishment and cross sell

Slash command: /replenishment-cross-sell

## Step 1: Remember what they bought last

Create a calculated user attribute named "last_consumable_product". Its value is the last value of product from the user's consumable purchase events.

## Step 2: Find who is due to reorder

Build a new segment of users named "Due to Reorder". A user is in it when they did consumable purchase at least once in the last 30 d and did not do consumable purchase in the last 25 d.

## Step 3: Write the reorder reminder

Write a reorder reminder email for users in the segment from "Find who is due to reorder". It names the product with the last_consumable_product attribute from "Remember what they bought last", says it is likely to run out within a few days, and has one button linking to the shop to reorder. Below it, as a cross sell, show two products from product catalog that are often bought together with what the reader bought recently, each with image, name and link. If the brand kit has no logo, use the brand name as a plain text header.

## Step 4: Write the reorder follow-up

Write a short second reorder reminder for the same users in the segment from "Find who is due to reorder". It has a different subject and opening line from "Write the reorder reminder", names the same last_consumable_product attribute, and has the same one button. No cross sell block. If the brand kit has no logo, use the brand name as a plain text header.

## Step 5: Remind before they run dry

Build an automation triggered when a user enters the segment from "Find who is due to reorder". It sends the email from "Write the reorder reminder" through email channel at once. After 3 days, if the user has not done consumable purchase since, it sends the email from "Write the reorder follow-up" once. A user can enter again after a later purchase.
