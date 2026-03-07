from odoo import models, fields, _


class ProjectTask(models.Model):
    _inherit = "project.task"
    _description = _("Agricultural Task")
    _order = "date_end desc, id desc"

    cycle_id = fields.Many2one(
        comodel_name="agri.cycle",
        string=_("Agricultural Cycle"),
        required=True,
        help=_("The agricultural cycle where this task is performed."),
    )

    project_id = fields.Many2one(
        comodel_name="project.project",
        string=_("Project"),
        related="cycle_id.project_id",
        store=True,
        readonly=True,
        help=_("Project is derived from the related agricultural cycle."),
    )
    
    task_type = fields.Selection(
        string=_("Task Type"),
        selection=[
            ("land_preparation", _("Land Preparation")),
            ("planting", _("Planting")),
            ("irrigation", _("Irrigation")),
            ("fertilization", _("Fertilization")),
            ("pest_control", _("Pest Control")),
            ("harvesting", _("Harvesting")),
            ("other", _("Other")),
        ],
        required=True,
        help=_("Type of agricultural task."),
    )
    
    plot_id = fields.Many2one(
        comodel_name="agri.plot",
        string=_("Plot"),
        related="cycle_id.plot_id",
        store=True,
        readonly=True,
        help=_("Plot where the task will be executed."),
    )

    input_usage_ids = fields.One2many(
        comodel_name="agri.input.usage",
        inverse_name="task_id",
        string=_("Input Usages"),
        help=_("Records of inputs applied for this task."),
    )

    equipment_usage_ids = fields.One2many(
        comodel_name="agri.equipment.usage",
        inverse_name="task_id",
        string=_("Equipment Usages"),
        help=_("Equipment usage records related to this task."),
    )

    area_hectares = fields.Float(
        string=_("Area (hectares)"),
        help=_("Area the task will be applied on, used for input/equipment planning."),
    )

    recommended_input_line_ids = fields.One2many(
        comodel_name="agri.task.input.recommendation",
        inverse_name="task_id",
        string=_("Recommended Inputs"),
        help=_("Suggested agricultural inputs with recommended quantities for this task."),
    )


class AgriTaskInputRecommendation(models.Model):
    _name = "agri.task.input.recommendation"
    _description = _("Task Input Recommendation")

    task_id = fields.Many2one(
        comodel_name="project.task",
        string=_("Task"),
        required=True,
        ondelete="cascade",
    )

    product_id = fields.Many2one(
        comodel_name="product.product",
        string=_("Input Product"),
        required=True,
        domain="[('is_agricultural_input','=',True)]",
    )

    recommended_qty = fields.Float(
        string=_("Recommended Quantity"),
        help=_("Quantity recommended for the task (in the specified UoM)."),
    )

    uom_id = fields.Many2one(
        comodel_name="uom.uom",
        string=_("Unit of Measure"),
    )
    