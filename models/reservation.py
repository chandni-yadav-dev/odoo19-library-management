
from odoo import models, fields, api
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

            if record.state != 'draft':
                continue

            if record.book_id.available_copies > 0:
                record.state = 'reserved'
                record.waiting_position = 0
            else:
                record.state = 'waiting'
                record._update_waiting_positions(record.book_id)

    def _update_waiting_positions(self, book):
        waiting_records = self.search([
            ('book_id', '=', book.id),
            ('state', '=', 'waiting'),
        ], order='reservation_date asc, id asc')

        for position, record in enumerate(waiting_records, start=1):
            record.waiting_position = position

    def action_fulfill(self):
        for record in self:
            if record.state != 'reserved':
                raise UserError(
                    "Only reserved books can be marked as fulfilled."
                )

            record.write({
                'state': 'fulfilled',
                'waiting_position': 0,
            })
            

    def action_cancel(self):
        for record in self:
            if record.state in ('fulfilled', 'cancelled'):
                raise UserError(
                    "This reservation cannot be cancelled."
                )

            book = record.book_id

            record.write({
                'state': 'cancelled',
                'waiting_position': 0,
            })

            if book:
                record._update_waiting_positions(book)
            

    def _check_book_availability(self):
        for record in self:
            if record.book_id.available_copies > 0:
                return True
        return False

    @api.model_create_multi
    def create(self, vals_list):
        for vals in vals_list:
            if vals.get('name', 'New') == 'New':
                vals['name'] = self.env['ir.sequence'].next_by_code(
                    'library.reservation'
                ) or 'New'

        return super().create(vals_list)