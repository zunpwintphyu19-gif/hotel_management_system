from odoo import models, fields, api, _
from odoo.exceptions import ValidationError, UserError
    
class RoomName(models.Model):
    _name = 'room.name' # inside psql table name will be hotel_floor
    _description = 'RoomName' # optional, just for description
    _inherit = ['mail.thread', 'mail.activity.mixin']

    name = fields.Char(string='Room Name', required=True)
    
    floor_name = fields.Many2one('hotel.floor', string='Floor Name')
    
    amentities = fields.Many2many('product.template', string='Amentities')
    
    charges = fields.Float(string='Charges')
    
    manager_name = fields.Char(string='Manager Name')
    
    room_image = fields.Image()
    
    status = fields.Selection([("available", "Available"),
                               ("reserved", "Reserved"),
                               ("occupied", "Occupied")],
                              default="available", string="Status",
                              help="Status of The Room",
                              tracking=True)
    
    def action_ava(self):
        self.status = 'available'
        
        print("-------------------avail----- ")

    def action_res(self):
        # မိမိ  status ဆိုတဲ့ field ကို reserved ဆိုတဲ့  key ကို   ပြောင်းလိုက်ပါမယ်။
        self.status = 'reserved'
        print("--")
        
    def action_occ(self):
        self.status = "occupied"
        print("---")
        
    room_type = fields.Selection([('single', 'Single'),
                                  ('double', 'Double'),
                                  ('dormitory', 'Dormitory')],
                                 required=True, string="Room Type",
                                 help="Automatically selects the Room Type",
                                 tracking=True,
                                 default="single")
    list_price = fields.Float(string='Rent', digits='Product Price',
                              help="The rent of the room.")
    num_person = fields.Integer(string='Number Of Persons',
                                required=True,
                                help="Automatically chooses the No. of Persons",
                                tracking=True,
                                compute="_compute_person", store = True)
    
    floor_manager = fields.Many2one('res.users', string='Manager',
                              related='floor_name.floor_manager')
    
    # @api.onchange("room_type")
    # def _onchange_room_type(self):
    #     if self.room_type == 'single':
    #         self.num_person = 1
    #     elif self.room_type == 'double':
    #         self.num_person = 2
    #     else:
    #         self.num_person = 4
    
    @api.depends("room_type")
    def _compute_person(self):
        for rec in self:
            if rec.room_type == 'single':
                rec.num_person = 1*1
            elif rec.room_type == 'double':
                rec.num_person = 1*2
            else:
                rec.num_person = 1*3
                
    # @api.onchange("list_price")
    # def _onchange_list_price(self):
    #     if self.list_price < 0:
    #         return {
    #             'warning': {
    #                 'title': "Warning",
    #                 'message': "List price must be grater than zero"
    #             }
    #         }
            
    @api.constrains("list_price")
    def _check_list_price(self):
        for rec in self:
            if rec.list_price < 0:
                raise UserError(
                    _("List price must be greater than zero")
                )
                
    _sql_constraints = [
        (
            "unique_room_name_per_floor",
            "unique(name, floor_name)",
            "Room name must be unique on same floor"
        )
    ]