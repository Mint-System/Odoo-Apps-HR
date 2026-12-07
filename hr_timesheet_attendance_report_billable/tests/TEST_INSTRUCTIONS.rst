Setup:

- Install hr_timesheet_attendance_report_billable
- Open Sales App
- Create service product "Test Service" with "Create on Order" set to "Task"
- Open Project App
- Create project "Test Billable" and enable "Billable" in the settings
- Create project "Test Internal" without "Billable"
- In "Test Internal" create task "Internal Task"

Link Tasks to Sales Order Lines:

- Open Sales App
- Create new quotation with arbitrary customer
- In tab "Other Info" set "Project" to "Test Billable"
- Add a line with "Test Service" and price 100
- Add a line with "Test Service" and price 0
- Confirm the order
- Open the project "Test Billable"
- Check if there are two tasks with "Sales Order Item" set to the two order lines

Log Hours:

- Open Timesheets App
- Log 1 hour today on the task linked to the line with price 100
- Log 1 hour today on the task linked to the line with price 0
- Log 1 hour today on "Internal Task"
- Open Attendances App
- Create an attendance for the same employee with check in today 08:00 and check out today 12:00

Check Report:

- Goto Timesheets > Reporting > Timesheets / Attendance Analysis
- Switch to pivot view and select the measures "Billable Timesheet Hours", "Non-Billable Timesheet Hours", "Internal Timesheet Hours" and the three ratios
- Check if for today "Attendance Time" is 4 hours, "Timesheets Time" is 3 hours and "Time Difference" is 1 hour
- Check if billable, non-billable and internal hours are 1 hour each
- Check if each ratio is 33%
- Group by month and check if the ratios are still computed from the sums
