---
frontmatter_id: move-task-when-pull-request-opens
slash_command: /move-task-when-pull-request-opens
description: Moves a task to In Progress as soon as a GitHub pull request that names its key opens.
author:
  name: Intempt Technologies
  first_name: Intempt
  last_name: Technologies
  company: Intempt
  org_name: intempt
classification:
  industry:
  - industry-agnostic
portable:
  summary: Moves a task to In Progress when a GitHub pull request that names it opens.
  parameters:
  - name: stage
    type: string
    label: Id of the stage the task moves to
    default: in_progress
    required: false
  requirements: []
  steps:
  - id: s1
    builds: automation
    uses:
    - stage
    instruction: 'Build an automation on tasks named "Move task when its pull request opens". It is triggered when the "Task pull request opened" event happens for a task. It has one step after the trigger, Update attribute, which sets the "Task stage" attribute of that same task to "{stage}". It runs every time the event happens for a task, and it does nothing else: it sends no message and changes no other field.'
---

# Move Task When Pull Request Opens

## Step 1: Move the task to in progress

Build an automation on tasks named "Move task when its pull request opens". It is triggered when the "Task pull request opened" event happens for a task. It has one step after the trigger, Update attribute, which sets the "Task stage" attribute of that same task to "in_progress". It runs every time the event happens for a task, and it does nothing else: it sends no message and changes no other field.
