from odoo import fields, models

class RoomService(models.Model):
    _name = 'room.service'
    _description = 'Room Service'
    
    name = fields.Char()
    unit_price = fields.Float()
    tax_ids = fields.Many2one('account.tax')
    