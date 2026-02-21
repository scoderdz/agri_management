from odoo import models, fields, api, _

class AgriEquipmentUsage(models.Model):
    _name = 'agri.equipment.usage'
    _description = _('Equipment Usage')

    equipment_id = fields.Many2one('maintenance.equipment', string=_('Equipment'), required=True, ondelete='cascade')
    date = fields.Datetime(string=_('Usage Date'), default=fields.Datetime.now, required=True)
    user_id = fields.Many2one('res.users', string=_('Operator'))
    hours = fields.Float(string=_('Hours Used'), digits='Hours')
    usage_type = fields.Selection([
        ('operation', _('Operation')),
        ('transport', _('Transport')),
        ('maintenance', _('Maintenance')),
        ('other', _('Other')),
    ], string=_('Usage Type'), default='operation')
    notes = fields.Text(string=_('Notes'))

    task_id = fields.Many2one('project.task', string=_('Related Task'), ondelete='set null')

    cycle_id = fields.Many2one(
        'agri.cycle',
        related='task_id.cycle_id',
        store=True,
        readonly=True,
        string=_('Crop Cycle'),
        help=_('Crop cycle derived from the related task to avoid duplication.'),
    )

    plot_id = fields.Many2one(
        'agri.plot',
        related='task_id.plot_id',
        store=True,
        readonly=True,
        string=_('Plot'),
        help=_('Plot derived from the related task.'),
    )

    @api.model
    def create(self, vals):
        # Update equipment status if usage type is maintenance
        record = super(AgriEquipmentUsage, self).create(vals)
        if record.usage_type == 'maintenance' and record.equipment_id:
            try:
                record.equipment_id.write({'status': 'maintenance'})
            except Exception:
                pass
        return record