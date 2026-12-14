from odoo import models, fields
# pyrefly: ignore [missing-import]
from odoo.exceptions import UserError


class LibraryReservation(models.Model):
    _name = "library.reservation"
    _description = "Library Book Reservation"
    _order = "reservation_date asc"

    name = fields.Char(
        string="Reservation Reference",
        required=True,
        copy=False,
        readonly=True,
        default="New"
    )

    member_id = fields.Many2one(
        "library.member",
        string="Member",
        required=True
    )

    book_id = fields.Many2one(
        "library.book",
        string="Book",
        required=True
    )

    reservation_date = fields.Date(
        string="Reservation Date",
        default=fields.Date.today,
        required=True
    )

    state = fields.Selection([
        ('draft', 'Draft'),
        ('reserved', 'Reserved'),
        ('waiting', 'Waiting'),
        ('fulfilled', 'Fulfilled'),
        ('cancelled', 'Cancelled'),
    ], string="Status", default="draft", required=True)

    waiting_position = fields.Integer(
        string="Waiting Position"
    )

    notes = fields.Text(
        string="Notes"
    )

    def action_reserve(self):
        for record in self:
            if not record.book_id:
                raise UserError("Please select a book.")

            if record.book_id.available_copies > 0:
               record.state = 'reserved'
            else:
                record.state = 'waiting'

    def _check_book_availability(self):
        for record in self:
            if record.book_id.available_copies > 0:
                return True
        return False