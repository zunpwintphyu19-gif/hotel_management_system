# -*- coding: utf-8 -*-

from datetime import datetime, timedelta
from odoo import api, fields, models, _
from odoo.exceptions import ValidationError


class RoomBooking(models.Model):
    """Model that handles the hotel room booking and all operations related
     to booking"""
    _name = "room.booking"  # room_booking table
    # self.env['room.booking']
    _description = "Hotel Room Reservation"
    # _inherits = 'sale.order'  # single
    _inherit = ['mail.thread', 'mail.activity.mixin']  # multiple

    name = fields.Char(
        string="Folio Number",
        readonly=True,
        index=True,
        default="Draft",
        help="Name of Folio"
    )

    partner_id = fields.Many2one(
        'res.partner',
        string="Customer",
        help="Customers of hotel",
        required=True
    )

    customer_invoice_address = fields.Char(
        string="Customer Invoice Address",
        help="Billing address for the customer"
    )

    date_order = fields.Datetime(
        string="Order Date",
        required=True,
        copy=False,
        help="Creation date of draft/sent orders, Confirmation date of confirmed orders",
        default=fields.Datetime.now
    )

    date_field = fields.Date()

    room_id = fields.Many2one('room.name', string='Room')
    
    total_price = fields.Float(string='Total Price', digits='Product Price',
                              help="The price of the room.")

    status = fields.Selection(
        [('draft', 'Draft'), ('reserved', 'Reserved'), ('check_in', 'Check In'), ('check_out', 'Check Out'), ('cancel', 'Cancelled'), ('done', 'Done')],
        string='Status',
        help='State of the Booking',
        default='draft',
        required=True,
        tracking=True
    )

    @api.model
    def create(self, vals):
        if not vals.get('name') or vals.get('name') == 'Draft':
            vals['name'] = self.env['ir.sequence'].next_by_code('rb') or _('New')
        return super().create(vals)