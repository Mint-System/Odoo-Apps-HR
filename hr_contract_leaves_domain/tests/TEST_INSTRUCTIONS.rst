Setup:

- Install hr_contract_leaves_domain
- Open Employees App
- Set "Overtime Ruleset" on the employee in tab "Settings"

Check Attendance Public Holiday:

- Open Time Off App
- Goto Configuration > Public Holidays menu
- Create a public holiday of 1 hour within the working hours of a working day
- Set "Time Type" to "Attendance"
- Open Attendances App
- Create an attendance for the employee on this day of 1 hour more than the planned working hours
- Check if "Worked Extra Hours" of the attendance is 2 hours

Check Other Public Holiday:

- Change "Time Type" of the public holiday to "Other"
- Open Attendances App
- Goto Configuration > Overtime Rulesets menu
- Open the ruleset of the employee and click "Regenerate overtimes"
- Check if "Worked Extra Hours" of the attendance is 1 hour
