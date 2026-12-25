---
frontmatter_id: move-task-when-pull-request-is-in-review
slash_command: /move-task-when-pull-request-is-in-review
description: Moves a task to Dev Review when a review is asked for or given on a GitHub pull request that names its key.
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
  summary: Moves a task to Dev Review when a review is asked for or given on its GitHub pull request.
  parameters:
  - name: stage
    type: string
    label: Id of the stage the task moves to
    default: dev_review
    required: false
  requirements: []
  steps:
  - id: s1
    builds: automation
    uses:
    - stage
    instruction: 'Build an automation on tasks named "Move task when its pull request is in review". It is triggered when the "Task pull request in review" event happens for a task. It has one step after the trigger, Update attribute, which sets the "Task stage" attribute of that same task to "{stage}". It runs every time the event happens for a task, and it does nothing else: it sends no message and changes no other field.'
---

# Move Task When Pull Request Is In Review

## Step 1: Move the task to review

Build an automation on tasks named "Move task when its pull request is in review". It is triggered when the "Task pull request in review" event happens for a task. It has one step after the trigger, Update attribute, which sets the "Task stage" attribute of that same task to "dev_review". It runs every time the event happens for a task, and it does nothing else: it sends no message and changes no other field.
