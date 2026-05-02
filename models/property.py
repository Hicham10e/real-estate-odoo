from odoo import models, fields, api
from odoo.exceptions import ValidationError


class Property(models.Model):
    _name = 'property'
    _description = 'Property Model for App One'
    _inherit = ['mail.thread', 'mail.activity.mixin']

    name = fields.Char(required=True,default='Mohamed',size=10,)
    description = fields.Text(tracking=True)
    postcode = fields.Char(required=True, string='Postal Code')
    date_available = fields.Date(tracking=True)
    expected_price = fields.Float()
    selling_price = fields.Float(digits=(0, 4))
    difference = fields.Float(compute='_compute_difference', store=True, readonly=True)
    bedrooms = fields.Integer()
    living_area = fields.Integer()
    facades = fields.Integer()
    garage = fields.Boolean()
    garden = fields.Boolean()
    garden_area = fields.Integer()
    status = fields.Selection([
        ('draft', 'Draft'),
        ('sold', 'Sold'),
        ('pending', 'Pending'),
        ],default='draft')    
    garden_orientation = fields.Selection([
        ('north', 'North'),('south', 'South'),
        ('east', 'East'),('west', 'West')])

    owner_id = fields.Many2one('owner', string='Owner')
    client_id = fields.Many2one('client', string='Client')
    owner_phone = fields.Char(related='owner_id.phone', string='Owner Phone',readonly=True)
    owner_address = fields.Char(related='owner_id.address', string='Owner Address', readonly=True)
    active = fields.Boolean(default=True)

    _sql_constraints = [
    ('name_unique', 'unique(name)', 'The name must be unique.'),
]
    line_ids = fields.One2many('property.line', 'property_id', string='Property Lines')


    @api.constrains('bedrooms')
    def check_bedrooms(self):
        for record in self:
            if record.bedrooms == 0:
                raise ValidationError("Warning: Bedrooms cannot be zero.")

    def action_draft(self):
            for rec in self:
                print("Setting property to draft:")
                rec.status = 'draft'
    def action_sold(self):
            for rec in self:
                print("Setting property to sold:")
                rec.status = 'sold'
    def action_pending(self):
            for rec in self:
                print("Setting property to pending:")
                rec.status = 'pending'

    @api.depends('selling_price', 'expected_price')
    def _compute_difference(self):
        for rec in self:
            rec.difference = rec.selling_price - rec.expected_price


   # @api.model_create_multi
   # def create(self, vals_list):
    #    res= super(Property, self).create(vals_list)
     #   print("Property created with values:", vals_list)
      #  return res
    

    
   # def write(self, vals):
    #    res = super(Property, self).write(vals)
     #   print("Property updated with values:", vals)
      #  return res
    
    #def unlink(self):
     #   res = super(Property, self).unlink()
      #  print("Deleting property:")
       # return res
     

class PropertyLine(models.Model):
    _name = 'property.line'
    _description = 'Property Line Model for App One'

    property_id = fields.Many2one('property', string='Property')
    area = fields.Float()
    description = fields.Text()