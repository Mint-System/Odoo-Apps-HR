Setup:

- Install hr_employee_attendance_report
- Open Attendances App
- Goto Configuration > Settings menu
- Set "Extra Hours Validation" to "Automatically Approved"
- Set "Overtime Ruleset" on the employee in tab "Settings"
- On Ruleset click "Regenerate overtimes".
- Save changes

Create Data:

- Open Attendances App
- Create attendances for an employee with working hours in the last month
- Make at least one attendance longer than the planned working hours
- Open Time Off App
- Create an allocation and a time off for the same employee in the last month

Check Report from Employee:

- Open Employees App in list view
- Select the employee
- Click Print > "Attendance Report Select Period"
- Set "From" and "Until" to the last month
- Click "Print"
- Check if planned hours, leave hours, worked hours and overtime are shown per day
- Check if "Overtime" and "Overtime Total" in the summary match
- Check if the allocation is listed in "Leave Allocations"

Check Report from User:

- Open Settings > Users & Companies > Users
- Select the user linked to the employee
- Click Print > "Attendance Report"
- Check if the report for the last month is shown
