from odoo import models, fields, api, _
from odoo.exceptions import UserError


class AgriInputUsage(models.Model):
    _name = "agri.input.usage"
    _description = _("Agricultural Input Usage")
    _order = "application_date desc"

    name = fields.Char(
        string=_("Reference"),
        required=True,
        copy=False,
        default=lambda self: _("New")
    )

    cycle_id = fields.Many2one(
        "agri.cycle",
        string=_("Crop Cycle"),
        related="task_id.cycle_id",
        store=True,
        readonly=True,
        help=_("Crop cycle derived from the related task"),
    )

    plot_id = fields.Many2one(
        'agri.plot',
        related='task_id.plot_id',
        store=True,
        readonly=True,
        string=_('Plot'),
        help=_('Plot derived from the related task.'),
    )

    product_id = fields.Many2one(
        "product.product",
        string=_("Input Product"),
        required=True,
        domain="[('is_agricultural_input', '=', True)]"
    )

    quantity_used = fields.Float(
        string=_("Quantity Used"),
        required=True
    )

    uom_id = fields.Many2one(
        "uom.uom",
        string=_("Unit of Measure"),
        required=True
    )

    application_date = fields.Date(
        string=_("Application Date"),
        required=True,
        default=fields.Date.today
    )

    move_id = fields.Many2one(
        "stock.move",
        string=_("Stock Move"),
        readonly=True
    )

    task_id = fields.Many2one(
        "project.task",
        string=_("Related Task"),
        ondelete="set null",
        help=_("Optional link to the agricultural task that triggered this input usage."),
    )

    state = fields.Selection([
        ("draft", _("Draft")),
        ("done", _("Applied")),
        ("cancel", _("Cancelled")),
    ], default="draft", string=_("Status"))

    @api.model
    def create(self, vals):
        if vals.get("name", _("New")) == _("New"):
            vals["name"] = self.env["ir.sequence"].next_by_code(
                "agri.input.usage"
            ) or _("New")
        return super().create(vals)
    
    def action_apply(self):
        for record in self:
            if record.state != "draft":
                raise UserError(_("Only draft records can be applied."))

        if record.quantity_used <= 0:
            raise UserError(_("Quantity must be greater than zero."))

        warehouse = self.env["stock.warehouse"].search([], limit=1)
        if not warehouse:
            raise UserError(_("No warehouse configured."))

        source_location = warehouse.lot_stock_id
        destination_location = self.env['stock.location'].search([('usage', '=', 'production')], limit=1)
        if not destination_location:
            raise UserError(_("Production location not found."))

        move = self.env["stock.move"].create({
            "name": record.name,
            "product_id": record.product_id.id,
            "product_uom_qty": record.quantity_used,
            "product_uom": record.uom_id.id,
            "location_id": source_location.id,
            "location_dest_id": destination_location.id,
        })

        move._action_confirm()
        move._action_done()

        record.move_id = move.id
        record.state = "done"

    
    def action_cancel(self):
        for record in self:
            if record.state != "draft":
                raise UserError(_("Only draft records can be cancelled."))
            record.state = "cancel"