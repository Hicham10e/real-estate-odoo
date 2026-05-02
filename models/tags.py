from odoo import models, fields, api

class Tags(models.Model):
    _name = 'tags'
    _description = 'Tags'
    _rec_name = 'name'
    _order = 'name'
    
    name = fields.Char(string='Name', required=True)
    color = fields.Integer(string='Color')