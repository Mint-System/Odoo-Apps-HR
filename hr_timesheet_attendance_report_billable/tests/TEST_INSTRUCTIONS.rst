Setup:

- Install hr_timesheet_attendance_report_billable
- Open Sales App
- Create service product "Test Service" with "Create on Order" set to "Task"
- Create service product "Test Courtesy" with internal reference "KUL" and "Create on Order" set to "Task"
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
- Add a line with "Test Courtesy" and price 0
- Confirm the order
- Open the project "Test Billable"
- Check if there are three tasks with "Sales Order Item" set to the three order lines

Log Hours:

- Open Timesheets App
- Log 1 hour today on the task linked to "Test Service" with price 100
- Log 1 hour today on the task linked to "Test Service" with price 0
- Log 1 hour today on the task linked to "Test Courtesy"
- Log 1 hour today on "Internal Task"
- Open Attendances App
- Create an attendance for the same employee with check in today 08:00 and check out today 12:00

Check Report:

- Goto Timesheets > Reporting > Timesheets / Attendance Analysis
- Switch to pivot view and select the measures "Billable", "Non-Billable", "Courtesy", "Internal", "Total Billable" and the five ratios
- Check if for today "Attendance Time" is 4 hours, "Timesheets Time" is 4 hours and "Time Difference" is 0 hours
- Check if billable, non-billable, courtesy and internal hours are 1 hour each
- Check if "Total Billable" is 2 hours
- Check if "Billable %", "Non-Billable %", "Courtesy %" and "Internal %" are 25% each
- Check if "Total Billable %" is 50%
- Group by month and check if the ratios are still computed from the sums
