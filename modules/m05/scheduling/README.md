# Scheduling concepts

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objective

Compare scheduling models without installing persistent jobs

## Prerequisites

[Idempotency and dry runs](../idempotency/README.md)

## Concepts

Scheduling separates a trigger from the action it starts. Cron commonly uses calendar expressions; launchd on macOS supports calendar or interval triggers; Windows Task Scheduler uses configured triggers and actions. Their handling of missed runs, sleep, time zones, environment and overlapping instances differs. A schedule is not proof that a task completed.

## Examples

Documentation only: compare a fictional report at 08:00 local time on weekdays. Cron uses the familiar five-field calendar representation, here `0 8 * * 1-5` as a time expression only, not an installed entry. launchd would require calendar criteria for the weekdays. Windows Task Scheduler would use a weekly trigger with selected weekdays and a configured action. These are conceptual comparisons, not installation instructions. Bash, Zsh, CMD and PowerShell can supply script actions appropriate to their environments; the shell itself is not the scheduler. For all three models, describe an explicit working directory, trusted interpreter, permitted account, finite duration, sanitized logs and a policy for missed or overlapping runs. No actual scheduler is invoked.

[M05 specification](../../../docs/specs/shell-scripting-automation/README.md)

## Expected results

A written schedule and a decision table, not a running job. If Monday's run fails, its nonzero status and fixed event are recorded in the fictional table; if a run overlaps, the proposed policy prevents simultaneous writes. No claim about actual scheduler behavior or native verification.

## Common errors

Do not assume a scheduled task inherits the interactive environment, runs after every missed trigger or has the same account privileges. Do not assume time-zone and daylight-saving behavior is identical. A completed trigger is not a successful script.

## Safety

Do not install or modify cron entries, launch agents, scheduled tasks, services or persistent jobs. Do not run scheduler commands, use real credentials or elevate. Keep this activity entirely on paper with fictional times and outcomes; no filesystem or system mutations.

## Guided activity

Draw a weekly calendar and describe three hypothetical outcomes: normal completion, missed trigger while asleep and previous run still active. For each, state the intended policy, evidence and whether the report should be retried. Compare the three scheduler models without installing anything.

## Summary

Design the action, trigger and failure policy separately; scheduling is documentary only in M05.

## Navigation

[Guide](../../../README.md) · [Previous: Idempotency and dry runs](../idempotency/README.md) · [Next: Portable automation](../portable-automation/README.md)
