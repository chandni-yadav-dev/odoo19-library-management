from odoo import models, fields


class LibraryFine(models.Model):
    _name = "library.fine"
    _description = "Library Fine"

    name = fields.Char(
        string="Fine Reference",
        required=True,
        default="New"
    )

    member_id = fields.Many2one(
        "library.member",
        string="Member",
        required=True
    )

    issue_id = fields.Many2one(
        "library.issue",
        string="Issue"
    )

    book_id = fields.Many2one(
        "library.book",
        string="Book"
    )

    fine_amount = fields.Float(
        string="Fine Amount"
    )

    fine_date = fields.Date(
        string="Fine Date",
        default=fields.Date.today
    )

    state = fields.Selection([
        ('unpaid', 'Unpaid'),
        ('paid', 'Paid'),
        ('cancelled', 'Cancelled'),
    ], default='unpaid', string="Status")

    payment_date = fields.Date(
    string="Payment Date",
    readonly=True
    )

    def action_pay_fine(self):
     for record in self:
        if record.state == 'unpaid':
            record.write({
                'state': 'paid',
                'payment_date': fields.Date.today(),
            })