from odoo import models, fields, _

class AgriTask(models.Model):
    _name = "agri.task"
    _description = _("Agricultural Task")
    _order = "date desc, id desc"

    name = fields.Char(
        string=_("Task Name"),
        required=True,
        help=_("Name of the agricultural task."),
    )
    cycle_id = fields.Many2one(
        comodel_name="agri.cycle",
        string=_("Agricultural Cycle"),
        required=True,
        help=_("The agricultural cycle where this task is performed."),
    )
    scheduled_date = fields.Date(
        string=_("Scheduled Date"),
        required=True,
        default=fields.Date.context_today,
        help=_("Date when the task is scheduled."),
    )
    done_date = fields.Date(
        string=_("Completion Date"),
        help=_("Date when the task was completed."),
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
    description = fields.Text(
        string=_("Description"),
        help=_("Detailed description of the task."),
    )
    responsible_id = fields.Many2one(
        comodel_name="res.users",
        string=_("Responsible User"),
        help=_("User responsible for performing the task."),
    )
    status = fields.Selection(
        string=_("Status"),
        selection=[
            ("planned", _("Planned")),
            ("in_progress", _("In Progress")),
            ("completed", _("Completed")),
            ("canceled", _("Canceled")),
        ],
        default="planned",
        required=True,
        help=_("Current status of the task."),
    )
    