from odoo import models, fields,_


class ProductTemplate(models.Model):
    _inherit = "product.template"

    is_agricultural_input = fields.Boolean(
        string=_("Agricultural Input"),
        help=_("Indicates this product can be used as an agricultral input."),
        default=True,
    )
