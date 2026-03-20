import random
import string

from odoo import api, fields, models  # type: ignore
from odoo.tools.misc import format_date  # type: ignore
from odoo.exceptions import UserError  # type: ignore


class SaleOrder(models.Model):
    _inherit = "sale.order"

    responsible_employee_id = fields.Many2one(
        "hr.employee",
        string="Ответственный за выдачу товара",
    )

    new_field = fields.Char(
        string="New Field",
        default=lambda self: self._generate_random_string(),
    )

    @api.model
    def _generate_random_string(self):
        return "".join(random.choices(string.ascii_letters, k=10))

    @api.onchange("order_line", "date_order")
    def _onchange_update_new_field(self):
        if self.date_order and self.amount_total:
            date_value = format_date(
                self.env,
                self.date_order.date(),
                lang_code=self.env.user.lang,
            )
            total_value = f"{self.amount_total:.2f}"
            self.new_field = f"{date_value} + {total_value}"

    @api.onchange("new_field")
    def _onchange_new_field(self):
        if self.new_field and len(self.new_field) > 30:
            return {
                "warning": {
                    "title": "Ошибка ввода",
                    "message": "Длина текста должна быть меньше 30 символов!",
                }
            }
