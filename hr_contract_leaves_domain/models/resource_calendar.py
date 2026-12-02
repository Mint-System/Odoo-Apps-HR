
import logging

from odoo import models

_logger = logging.getLogger(__name__)


class ResourceCalendar(models.Model):
    _inherit = "resource.calendar"

    def _leave_intervals_batch(self, start_dt, end_dt, resources=None, domain=None, tz=None):
        if domain is None and self.env.context.get("leaves_domain_attendance"):
            domain = [("time_type", "in", ["leave", "attendance"])]
        return super()._leave_intervals_batch(start_dt, end_dt, resources=resources, domain=domain, tz=tz)
