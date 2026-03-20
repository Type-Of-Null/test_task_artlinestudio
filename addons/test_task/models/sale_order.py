from odoo import fields, models


class SaleOrder(models.Model):
    _inherit = "sale.order"

    responsible_employee_id = fields.Many2one(
        "hr.employee",
        string="Ответственный за выдачу товара",
        required=True,
    )
