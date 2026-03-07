from odoo import models, fields, api, _

class AgriCycle(models.Model):
    _name = "agri.cycle"
    _description = _("Agricultural Crop Cycles / Cultivation Plans")
    _order = "name"

    name = fields.Char(
        string=_("Name"),
        required=True,
        help=_("Name of the crop cycle."),
    )

    description = fields.Text(
        string=_("Description"),
        help=_("Detailed description of the crop cycle."),
    )

    plot_id = fields.Many2one(
        comodel_name="agri.plot",
        string=_("Related Plot"),
        required=True,
        help=_("The plot associated with this crop cycle."),
    )

    crop_id=fields.Many2one(
        comodel_name="agri.crop",
        string=_("Crop"),
        required=True,
        help=_("The crop being cultivated in this cycle."),
    )

    planting_date = fields.Date(
        string=_("Planting Date"),
        help=_("Date when the crop was planted."),
    )

    expected_harvest_date = fields.Date(
        string=_("Expected Harvest Date"),
        help=_("Projected date for harvesting the crop."),
    )

    actual_harvest_date = fields.Date(
        string=_("Actual Harvest Date"),
        help=_("Date when the crop was actually harvested."),
    )

    expected_yield = fields.Float(
        string=_("Expected Yield (tons)"),
        help=_("Projected yield for this crop cycle in tons."),
    )

    actual_yield = fields.Float(
        string=_("Actual Yield (tons)"),
        help=_("Actual yield for this crop cycle in tons."),
    )

    duration_days = fields.Integer(
        string=_("Duration (days)"),
        help=_("Typical duration of the crop cycle in days."),
    )

    status = fields.Selection(
        string=_("Status"),
        selection=[
            ("planned", _("Planned")),
            ("in_progress", _("In Progress")),
            ("completed", _("Completed")),
            ("failed", _("Failed")),
        ],
        default="planned",
        help=_("Current status of the crop cycle."),
    )

    notes = fields.Text(
        string=_("Notes"),
        help=_("Additional notes or observations about the crop cycle."),
    )

    task_ids = fields.One2many(
        comodel_name="project.task",
        inverse_name="cycle_id",
        string=_("Tasks"),
        help=_("Tasks associated with this crop cycle."),
    )

    project_id = fields.Many2one(
        comodel_name="project.project",
        string=_("Related Project"),
        help=_("The project associated with this crop cycle."),
    )

    harvest_ids = fields.One2many(
        comodel_name="agri.harvest",
        inverse_name="cycle_id",
        string=_("Harvests"),
        help=_("Harvests associated with this crop cycle."),
    )

    total_harvest_qty = fields.Float(
        string=_("Total Harvest Quantity"),
        compute="_compute_total_harvest",
        help=_("Total quantity of harvested products for this crop cycle."),
    )

    @api.model
    def create(self, vals):
        cycle = super().create(vals)
        project = self.env["project.project"].create({
                "name": f"Operations - {cycle.name}",
                })
        cycle.project_id = project.id
        return cycle

    def _compute_total_harvest(self):
        for rec in self:
            rec.total_harvest_qty = sum(
                rec.harvest_ids.filtered(
                    lambda h: h.state == "done"
                ).mapped("quantity")
            )

