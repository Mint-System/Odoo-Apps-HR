import logging

from odoo import api, models

_logger = logging.getLogger(__name__)


class AccountAnalyticLine(models.Model):
    _inherit = "account.analytic.line"

    @api.onchange("task_id", "unit_amount")
    def _check_limit_timehseet_amount(self):
        """Check if timesheeted amount surpasses the tasks planned hours."""
        for line in self.filtered(lambda l: l.task_id):
            line.task_id._check_limit_timehseet_amount(line.unit_amount, line)

    @api.model_create_multi
    def create(self, vals_list):
        """Check if timesheeted amount surpasses the tasks planned hours."""
        for vals in vals_list:
            task_id = self.env["project.task"].browse(vals.get("task_id"))
            if task_id:
                task_id._check_limit_timehseet_amount(vals.get("unit_amount") or 0.0)
        return super(AccountAnalyticLine, self).create(vals_list)

    def write(self, vals):
        """Check increased timesheeted amounts, e.g. from timer stop or grid edits."""
        if "unit_amount" not in vals and "task_id" not in vals:
            return super().write(vals)
        old_values = {line.id: (line.task_id, line.unit_amount) for line in self}
        res = super().write(vals)
        lines = self.filtered(
            lambda l: l.task_id != old_values[l.id][0] or l.unit_amount > old_values[l.id][1]
        )
        lines.task_id._check_limit_timehseet_amount()
        return res
