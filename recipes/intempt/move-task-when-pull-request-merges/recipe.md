---
frontmatter_id: move-task-when-pull-request-merges
slash_command: /move-task-when-pull-request-merges
description: Moves a task to Dev Review when the GitHub pull request that closes it merges into main.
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
  summary: Moves a task to Dev Review when the GitHub pull request that closes it merges into the branch you name.
  parameters:
  - name: stage
    type: string
    label: Id of the stage the task moves to
    default: dev_review
    required: false
  - name: target_branch
    type: string
    label: Branch the pull request merges into
    default: main
    required: false
  requirements: []
  steps:
  - id: s1
    builds: automation
    uses:
    - stage
    - target_branch
    instruction: 'Build an automation on tasks named "Move task when its pull request merges". It is triggered when the "Task pull request merged" event happens for a task and the event''s Target branch is "{target_branch}". It has one step after the trigger, Update attribute, which sets the "Task stage" attribute of that same task to "{stage}". It runs every time the event happens for a task, and it does nothing else: it sends no message and changes no other field.'
---

# Move Task When Pull Request Merges

## Step 1: Move the task to review

Build an automation on tasks named "Move task when its pull request merges". It is triggered when the "Task pull request merged" event happens for a task and the event's Target branch is "main". It has one step after the trigger, Update attribute, which sets the "Task stage" attribute of that same task to "dev_review". It runs every time the event happens for a task, and it does nothing else: it sends no message and changes no other field.
