from odoo import models, fields, api, _

class AgriHolding(models.Model):
    _name = "agri.holding"
    _description = _("Agricultural Holding")
    _order = "name"

    name = fields.Char(
        string=_("Name"),
        required=True,
        help=_("Name of the agricultural holding."),
    )

    code = fields.Char(
        string=_("Code"),
        required=True,
        unique=True,
        default=lambda self: _("New"),
        help=_("Unique code for the agricultural holding."),
    )

    address = fields.Text(
        string=_("Address"),
        help=_("Address of the agricultural holding."),
    )

    location = fields.Char(
        string=_("Location"),
        help=_("Geographical location of the holding."),
    )

    manager_id = fields.Many2one(
        comodel_name="res.partner",
        string=_("Manager"),
        domain=[("is_manager", "=", True)],
        help=_("The manager associated with this holding."),
    )

    size_hectares = fields.Float(
        string=_("Size (hectares)"),
        help=_("Total size of the agricultural holding in hectares."),
    )

    plots_ids = fields.One2many(
        comodel_name="agri.plot",
        inverse_name="holding_id",
        string=_("Plots"),
        help=_("All plots belonging to this agricultural holding."),
    )
    
    _sql_constraints = [
        (
            "code_unique",
            "unique(code)",
            "The code must be unique across all agricultural holdings.",
        ),
    ]

    @api.model
    def create(self, vals):
        if vals.get("code", _("New")) == _("New"):
            vals["code"] = self.env["ir.sequence"].next_by_code(
                "agri.holding"
            ) or _("New")
        return super().create(vals)