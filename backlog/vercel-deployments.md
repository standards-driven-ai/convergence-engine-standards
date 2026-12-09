---
backlog_item_uuid: fb2323b2-3e13-4838-bbc0-af27da38f337
backlog_item_slug: vercel-deployments
title: "A selectable standard for deploying to Vercel"
record_schema_version: 1
scope: repository
backlog_item_status: open
categories: [idea]
discovered_on: 2026-11-12
discovered_by: "Deploying a content site on 2026-11-12, when it was verified how skipped builds count against the plan's daily deployment limit"
trigger: "The first module in the standards repository's approved layout is created, or a second project deploys to Vercel"
concerns: [change-control, standards-packages]
related_records:
  - {record_kind: decision, record_uuid: e019e66b-44bf-4b55-88e9-98f2fc72f738, record_title: "Engines cite only the kernel and the standards they select, and state their own boundaries"}
---

# A selectable standard for deploying to Vercel

## What

A selectable standard, classified `technology: [vercel]`, that a project pins when it deploys to Vercel:

- **Only the default branch deploys automatically.** Git-triggered deployments are turned off for every other branch in the project's `vercel.json` (`git.deploymentEnabled`), so a push to a working branch builds nothing.
- **Previews are made on demand through the Vercel CLI**, from a task in the project's Taskfile (for example `task deploy-preview`) run in a worktree linked to the project (the CLI's `.vercel/` link, which stays git-ignored). A session deploys a preview at the end of a batch of work the owner should see, not after every commit.
- **No commit-message markers.** A marker such as `[deploy]` read by an Ignored Build Step is not used to choose which commits build.
- **Stay well under the plan's daily deployment limit.**
- Where the CLI is not on an agent's `PATH`, the task takes the CLI's location from an environment variable set on the member's machine. No token, project or team identifier, or machine path is written into the standard or the project's committed files.

## Why It Matters

On 2026-11-12 it was verified that a commit skipped by an Ignored Build Step still counts against the Hobby plan's limit of 100 deployments a day, so a marker-based approach spends the limit on builds that never run. Without the standard, each project rediscovers this by exhausting the limit, and previews pile up for commits nobody looks at.

## Context to Resume

- Practised on a content site since 2026-11-12; ruled on 2026-12-03 to become a selectable standard for Vercel use.
- Home: a module classified `technology: [vercel]`, in the directory its classification gives it (`guideline:classification-and-placement` § Directories), holding `module.yaml`, the standard, `decisions/` and `templates/`. Its slug names what it provides, for example "vercel deployments". Which slot it fills, if any, is open; deployment has no slot yet.
- Verify before writing: the Hobby limit and whether skipped builds count, at Vercel's own documentation (vercel.com/docs, limits and Ignored Build Step pages), with the date read. The figures above are the verification of 2026-11-12, not a reading of Vercel's documentation.

## Intended Shape

1. A module whose `standard.md` states the rules above, with a `vercel.json` fragment and a Taskfile task as templates.
2. A Decision in the module's `decisions/` recording why markers were dropped.
3. A check, where one is cheap: `vercel.json` restricts automatic deployments to the default branch, and `.vercel/` is git-ignored.
