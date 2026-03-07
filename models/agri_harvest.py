from odoo import models, fields, api, _
from odoo.exceptions import UserError


class AgriHarvest(models.Model):
    _name = "agri.harvest"
    _description = _("Agricultural Harvest")
    _order = "harvest_date desc"
    
    name = fields.Char(
        string=_("Reference"),
        required=True,
        copy=False,
        default=lambda self: _("New"),
    )

    task_id = fields.Many2one(
        "project.task",
        string=_("Harvest Task"),
        required=True,
        domain="[('task_type', '=', 'harvesting')]",
        ondelete="restrict"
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
        related="cycle_id.plot_id",
        store=True,
        readonly=True
    )

    product_id = fields.Many2one(
        "product.product",
        related="cycle_id.crop_id.product_id",
        store=True,
        readonly=True,
        string=_("Harvested Product"),
        help=_("Product is derived from the crop set on the related cycle."),
    )

    quantity = fields.Float(
        string=_("Harvest Quantity"),
        required=True
    )

    uom_id = fields.Many2one(
        "uom.uom",
        string=_("Unit of Measure"),
        required=True
    )

    harvest_date = fields.Date(
        default=fields.Date.today,
        required=True
    )

    move_id = fields.Many2one(
        "stock.move",
        string=_("Stock Move"),
        readonly=True
    )

    state = fields.Selection([
        ("draft", _("Draft")),
        ("done", _("Confirmed")),
        ("cancel", _("Cancelled")),
    ], default="draft", tracking=True)

    @api.constrains("task_id")
    def _check_task_cycle(self):
        for rec in self:
            if not rec.task_id.cycle_id:
                raise UserError(
                    _("Harvest task must be linked to a crop cycle.")
                )

    @api.model
    def create(self, vals):
        if vals.get("name", _("New")) == _("New"):
            vals["name"] = self.env["ir.sequence"].next_by_code(
                "agri.harvest"
            ) or _("New")
        return super().create(vals)
    
    def action_apply(self):
        for record in self:
            if record.state != "draft":
                raise UserError(_("Only draft records can be applied."))

            if record.quantity <= 0:
                raise UserError(_("Quantity must be greater than zero."))

            warehouse = self.env["stock.warehouse"].search([], limit=1)

            if not warehouse:
                raise UserError(_("No warehouse configured."))

            production_location = self.env['stock.location'].search([('usage', '=', 'production')], limit=1)
            if not production_location:
                raise UserError(_("Production location not found."))

            move = self.env["stock.move"].create({
                "name": record.name,
                "product_id": record.product_id.id,
                "product_uom_qty": record.quantity,
                "product_uom": record.uom_id.id,
                "location_id": production_location.id,
                "location_dest_id": warehouse.lot_stock_id.id,
            })

            move._action_confirm()
            move._action_done()

            record.move_id = move.id
            record.state = "done"
    
    def action_cancel(self):
        for record in self:
            if record.move_id:
                record.move_id._action_cancel()
            record.state = "cancel"