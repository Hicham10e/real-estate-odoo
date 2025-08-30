from odoo import models, fields


class Owner(models.Model):
    _name = 'owner'
    _description = 'owner Model for App One'

    name = fields.Char()
    address = fields.Char()
    phone = fields.Char()
    property_ids = fields.One2many('property', 'owner_id', string='Properties')
            