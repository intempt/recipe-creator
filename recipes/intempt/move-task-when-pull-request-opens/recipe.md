---
frontmatter_id: move-task-when-pull-request-opens
slash_command: /move-task-when-pull-request-opens
description: Moves a task to review as soon as a GitHub pull request that names its key opens.
author:
  name: Intempt Technologies
  first_name: Intempt
  last_name: Technologies
  company: Intempt
  org_name: intempt
---

# Move Task When Pull Request Opens

## Step 1: Move the task to review

Build an automation on tasks named "Move task when its pull request opens". It is triggered when the "Task pull request opened" event happens for a task. It sets the Stage of that task to "Dev Review". It runs every time the event happens for a task, and it does nothing else: it sends no message and changes no other field.
