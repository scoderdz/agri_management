from odoo import models, fields, _

class ResPartner(models.Model):
    _inherit = "res.partner"

    is_manager = fields.Boolean(
        string=_("Is Manager"),
        help=_("Indicates whether this partner can be selected as a manager for an agricultural holding."),
        default=False,
    )