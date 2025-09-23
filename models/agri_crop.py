from odoo import models, fields, _

class AgriCrop(models.Model):
    _name = "agri.crop"
    _description = _("Agricultural Crop")
    _order = "name"

    name = fields.Char(
        string=_("Name"),
        required=True,
        help=_("Name of the agricultural crop."),
    )
    code = fields.Char(
        string=_("Code"),
        required=True,
        unique=True,
        help=_("Unique code for the agricultural crop."),
    )
    scientific_name = fields.Char(
        string=_("Scientific Name"),
        help=_("Scientific (Latin) name of the crop."),
    )
    variety = fields.Char(
        string=_("Variety"),
        help=_("Specific variety or cultivar of the crop."),
    )
    crop_type = fields.Selection(
        string=_("Crop Type"),
        selection=[
            ("cereal", _("Cereal")),
            ("vegetable", _("Vegetable")),
            ("fruit", _("Fruit")),
            ("legume", _("Legume")),
            ("root", _("Root")),
            ("other", _("Other")),
        ],
        help=_("Type of the agricultural crop."),
    )
    growth_duration_days = fields.Integer(
        string=_("Growth Duration (days)"),
        help=_("Typical growth duration of the crop in days."),
    )
    optimal_soil_ph = fields.Float(
        string=_("Optimal Soil pH"),
        help=_("Optimal soil pH level for growing this crop."),
    )
    water_requirement_mm = fields.Float(
        string=_("Water Requirement (mm)"),
        help=_("Average water requirement for this crop in millimeters."),
    )
    product_id = fields.Many2one(
        comodel_name="product.product",
        string=_("Related Product"),
        required=True,
        help=_("The product associated with this crop."),
    )
    _sql_constraints = [
        (
            "code_unique",
            "unique(code)",
            "The code must be unique across all agricultural crops.",
        ),
    ]