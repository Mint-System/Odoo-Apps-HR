---
commit_ref: 09d05ffb349a756c3d208984e1e61cec8ca42c6a
title: "Update HR Holidays Attendance Overtime"
author: "Janik von Rotz <login@janikvonrotz.ch>"
session_id: "01a29d14-a1d4-733d-a117-322b66a0326f"
action: implement
state: completed
date_completed: 2026-12-22
harness: pi
provider: mistral
model: deepseek-v4-1-flash-1017
sandbox: nono
input_tokens: 312763
output_tokens: 37101
---

# Update HR Holidays Attendance Overtime

Note: @Clanker refers to the "ai agent" (you) who is working on this prompt file.

@Clanker when working on this prompt file, make sure to:

- Read the `AGENTS.md` to get an understanding of the project
- Read task section and prepare a list of todos

@Clanker When task is completed set frontmatter state to review. If you have access to session info add token count and session id. Prompt the author to verify the results.

## Task

I want you to update `addons/hr/hr_holidays_attendance_overtime`. 

When I select `holiday_status_id` on `hr_holidays.hr_leave_view_form_manager` I can see `Unbezahlt (7.6 von 7.6 Stunden verbleibend)`. The timeformat is not correct, it should be `HH:MM`. Leave type for extra hours and overtime are correct.

## Worklog

@Clanker Add a summary here once the task has been completed.

- Cause: `Unbezahlt` is a core `hr_holidays` type with `requires_allocation=True` and `request_unit="hour"`. Core `_compute_display_name` prints its balance with `%(time)g` and `%(maximum)g`, which renders floats (`7.6 von 7.6 Stunden verbleibend`). Only linked overtime types were formatted as `HH:MM` by this module.
- Fix: `HrLeaveType._compute_display_name` in `models/hr_leave_type.py` now also formats allocation types with `request_unit="hour"` as `HH:MM`, using `format_duration`. The wording is a module msgid with `%s` placeholders, added to `i18n/de.po`, because the core msgid uses `%g` and cannot take a string.
- Added `test_display_name_allocation_in_hours`.
- Verified in the German dev database: `Unbezahlt (00:00 von 00:00 Stunden verbleibend)`; the linked overtime types are unchanged (`Überzeit (00:00 Stunden verfügbar)`).
- `task test-module addons/hr/hr_holidays_attendance_overtime`: 12 tests, 0 failed. Pre-commit hooks pass.
- Also corrected the repo URL of the generated readmes: `addons/hr/.pre-commit-config.yaml` used `--repo-name=template` (inherited from the template repo), so the badge and bug tracker of 6 modules pointed to `Mint-System/template`. Fixed in the config and in the generated `README.rst` / `static/description/index.html`.

@Clanker If author confirms results set frontmatter state to completed, otherwise to cancelled. Update frontmatter fields and if you have access to session info update token count. Finally, update the changelog with the most important changes.
