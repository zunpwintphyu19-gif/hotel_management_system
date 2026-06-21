from odoo import models, fields
    
class RoomName(models.Model):
    _name = 'room.name' # inside psql table name will be hotel_floor
    _description = 'RoomName' # optional, just for description

    name = fields.Char(string='Room Name', required=True)