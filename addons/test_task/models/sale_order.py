import random
import string

from odoo import api, fields, models


class SaleOrder(models.Model):
    _inherit = "sale.order"

    responsible_employee_id = fields.Many2one(
        "hr.employee",
        string="Ответственный за выдачу товара",
        required=False,
    )

    new_field = fields.Char(
        string="New Field",
        default=lambda self: self._generate_random_string(),
    )

    @api.model
    def _generate_random_string(self):
        return "".join(random.choices(string.ascii_letters, k=10))
