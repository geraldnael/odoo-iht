from odoo import models
from odoo.exceptions import UserError


class SaleOrder(models.Model):
    _inherit = 'sale.order'

    def action_confirm(self):
        # Skip validasi saat install demo data
        if not self.env.context.get('install_demo'):
            for order in self:
                if order.amount_total < 500000:
                    raise UserError(
                        "Minimal order value adalah 500.000\n"
                        f"Total order saat ini: Rp {order.amount_total:,.0f}"
                    )

        return super().action_confirm()
