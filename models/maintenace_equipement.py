from odoo import models, fields, api, _

class MaintenanceEquipment(models.Model):
    _inherit = 'maintenance.equipment'
    
    is_agricultural_equipment = fields.Boolean(string=_('Is Agricultural Equipment'), default=True)
    
    # Agricultural-specific equipment type
    equipment_type = fields.Selection([
        ('pump', _('Pump')),
        ('irrigation', _('Irrigation System')),
        ('processing', _('Processing Machine')),
        ('tractor', _('Tractor')),
        ('harvester', _('Harvester')),
        ('plough', _('Plough')),
        ('sprayer', _('Sprayer')),
        ('other', _('Other'))
    ], string=_('Equipment Type'), tracking=True)
    
    # Power/fuel source for agricultural equipment
    power_source = fields.Selection([
        ('electric', _('Electric')),
        ('diesel', _('Diesel')),
        ('petrol', _('Petrol')),
        ('solar', _('Solar')),
        ('manual', _('Manual')),
        ('other', _('Other'))
    ], string=_('Power Source'), help=_('Energy source for the equipment'))
    
    location = fields.Char(string=_('Location'), help=_('Physical location/field where equipment is stored'))
    
    # Equipment specifications
    capacity = fields.Float(string=_('Capacity'), help=_('Equipment capacity'))
    capacity_unit = fields.Char(string=_('Capacity Unit'), help=_('e.g., liters, kg, hectares/hour'))
    
    # Agricultural-specific details
    working_area = fields.Float(string=_('Working Area'), help=_('Area covered per operation (hectares)'))
    fuel_consumption = fields.Float(string=_('Fuel Consumption'), help=_('Fuel consumption per hour or per hectare'))
    fuel_type = fields.Selection([
        ('diesel', _('Diesel')),
        ('petrol', _('Petrol')),
        ('electricity', _('Electricity')),
        ('lpg', _('LPG')),
        ('other', _('Other'))
    ], string=_('Fuel Type'))
    
    # Usage tracking
    usage_ids = fields.One2many('agri.equipment.usage', 'equipment_id', string=_('Usage Records'))
    total_hours = fields.Float(string=_('Total Operating Hours'), compute='_compute_total_hours', store=True)
    
    notes = fields.Text(string=_('Notes'))
    
    @api.depends('usage_ids.hours')
    def _compute_total_hours(self):
        for record in self:
            record.total_hours = sum(record.usage_ids.mapped('hours'))
    
    @api.onchange('last_maintenance_date', 'maintenance_interval')
    def _onchange_next_maintenance(self):
        if self.last_maintenance_date and self.maintenance_interval:
            next_date = fields.Date.add(self.last_maintenance_date, days=self.maintenance_interval)
            self.next_maintenance_date = next_date



