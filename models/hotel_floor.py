from odoo import models, fields

class HotelFloors(models.Model):
    _name = 'hotel.floor' # inside psql table name will be hotel_floor
    _description = 'Hotel Floors' # optional, just for description

    name = fields.Char(string='Floor Name', required=True)
    floor_number = fields.Integer(string='Floor Number', required=True)
    manager_name = fields.Char(string='Manager Name')
    
    floor_manager = fields.Many2one('res.users')