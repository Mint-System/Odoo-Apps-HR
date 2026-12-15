# License AGPL-3.0 or later (https://www.gnu.org/licenses/agpl).

import logging
from datetime import date, datetime, time

from pytz import timezone

from odoo import models
from odoo.tools.intervals import Intervals

_logger = logging.getLogger(__name__)


class Employee(models.Model):
    _inherit = "hr.employee"

    def _get_schedules_by_employee_by_work_type(self, start, stop, version_periods_by_employee):
        """Also subtract public holidays with time_type 'attendance' from planned hours."""
        version_periods_by_employee = {
            employee: [
                (p_start, p_stop, version.with_context(leaves_domain_attendance=True))
                for p_start, p_stop, version in periods
            ]
            for employee, periods in version_periods_by_employee.items()
        }
        return super()._get_schedules_by_employee_by_work_type(start, stop, version_periods_by_employee)

    def _get_expected_attendances(self, date_from, date_to):
        """Copy of core method, but also subtract leaves with time_type 'attendance'."""
        self.ensure_one()
        valid_versions = self.sudo()._get_versions_with_contract_overlap_with_period(date_from.date(), date_to.date())
        employee_tz = timezone(self.tz) if self.tz else None
        if not valid_versions:
            calendar = self.resource_calendar_id or self.company_id.resource_calendar_id
            calendar_intervals = calendar._work_intervals_batch(
                date_from,
                date_to,
                tz=employee_tz,
                resources=self.resource_id,
                compute_leaves=True,
                domain=[
                    ("company_id", "in", [False, self.company_id.id]),
                    ("time_type", "in", ["leave", "attendance"]),
                ],
            )[self.resource_id.id]
            return calendar_intervals
        duration_data = Intervals()
        version_prev = datetime.combine(valid_versions[0].date_start, time.min, employee_tz)
        for version in valid_versions:
            version_start = datetime.combine(version.date_start, time.min, employee_tz)
            contract_start = datetime.combine(version.contract_date_start, time.min, employee_tz)
            version_end = datetime.combine(version.date_end or date.max, time.max, employee_tz)
            calendar = version.resource_calendar_id or version.company_id.resource_calendar_id
            start_date = version_start if version_prev < version_start else contract_start
            version_intervals = calendar._work_intervals_batch(
                max(date_from, start_date),
                min(date_to, version_end),
                tz=employee_tz,
                resources=self.resource_id,
                compute_leaves=True,
                domain=[
                    ("company_id", "in", [False, self.company_id.id]),
                    ("time_type", "in", ["leave", "attendance"]),
                ],
            )[self.resource_id.id]
            duration_data = duration_data | version_intervals
        return duration_data
