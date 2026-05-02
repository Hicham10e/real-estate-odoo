from odoo import models, fields

class Building(models.Model):
    _name = 'building'
    _description = 'Building Model for App One'
    _inherit = ['mail.thread', 'mail.activity.mixin']


    name = fields.Char(required=True)
    number_of_floors = fields.Integer()
    code = fields.Char()
    active = fields.Boolean(default=True) 
    