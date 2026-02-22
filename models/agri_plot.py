from odoo import models, fields, api, _

class AgriPlot(models.Model):
    _name = "agri.plot"
    _description = _("Agricultural Plot")
    _order = "name"

    name = fields.Char(
        string=_("Name"),
        required=True,
        help=_("Name of the agricultural plot."),
    )

    code = fields.Char(
        string=_("Code"),
        required=True,
        unique=True,
        default=lambda self: _("New"),
        help=_("Unique code for the agricultural plot."),
    )

    holding_id = fields.Many2one(
        comodel_name="agri.holding",
        string=_("Agricultural Holding"),
        required=True,
        help=_("The agricultural holding this plot belongs to."),
    )

    area_hectares = fields.Float(
        string=_("Area (hectares)"),
        help=_("Total area of the plot in hectares."),
    )

    soil_type = fields.Selection(
        string=_("Soil Type"),
        selection=[
            ("clay", _("Clay")),
            ("sandy", _("Sandy")),
            ("loamy", _("Loamy")),
            ("silty", _("Silty")),
            ("peaty", _("Peaty")),
            ("chalky", _("Chalky")),
            ("other", _("Other")),
        ],
        help=_("Type of soil in this plot."),
    )

    irrigation_type = fields.Selection(
        string=_("Irrigation Type"),
        selection=[
            ("drip", _("Drip")),
            ("sprinkler", _("Sprinkler")),
            ("rain-fed", _("Rain-fed")),
            ("other", _("Other")),
        ],
        help=_("Type of irrigation used for this plot."),
    )
    
    gps_coordinates = fields.Char(
        string=_("GPS Coordinates"),
        help=_("GPS coordinates of the plot."),
    )

    _sql_constraints = [
        (
            "code_unique",
            "unique(code)",
            "The code must be unique across all agricultural plots.",
        ),
    ]

    @api.model
    def create(self, vals):
        if vals.get("name", _("New")) == _("New"):
            vals["name"] = self.env["ir.sequence"].next_by_code(
                "agri.plot"
            ) or _("New")
        return super().create(vals)