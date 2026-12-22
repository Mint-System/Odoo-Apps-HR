---
commit_ref:
title: "Update HR Holidays Attendance Overtime"
author: "Janik von Rotz <login@janikvonrotz.ch>"
session_id:
action: implement
state: draft
date_completed: YYYY-MM-DD
harness:
provider:
model:
sandbox:
input_tokens:
output_tokens:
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

@Clanker If author confirms results set frontmatter state to completed, otherwise to cancelled. Update frontmatter fields and if you have access to session info update token count. Finally, update the changelog with the most important changes.
