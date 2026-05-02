from odoo import models, fields, api 

class Client(models.Model):
    _name = 'client'
    _inherit = 'owner'

    property_ids = fields.One2many('property', 'client_id')
    property_count = fields.Integer(compute='_compute_property_count')
    

    @api.depends('property_ids')
    def _compute_property_count(self):
        for rec in self:
            rec.property_count = len(rec.property_ids)


