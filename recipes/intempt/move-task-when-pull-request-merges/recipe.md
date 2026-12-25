---
frontmatter_id: move-task-when-pull-request-merges
slash_command: /move-task-when-pull-request-merges
description: Moves a task to product review when a GitHub pull request that names its key merges into main.
author:
  name: Intempt Technologies
  first_name: Intempt
  last_name: Technologies
  company: Intempt
  org_name: intempt
---

# Move Task When Pull Request Merges

## Step 1: Move the task to product review

Build an automation on tasks named "Move task when its pull request merges". It is triggered when the "Task pull request merged" event happens for a task and the event's Target branch is "main". It sets the Stage of that task to "Product Review". It runs every time the event happens for a task, and it does nothing else: it sends no message and changes no other field.
