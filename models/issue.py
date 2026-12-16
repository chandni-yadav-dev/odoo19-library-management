from odoo import models, fields, api
# pyrefly: ignore[missing-import]
from odoo.exceptions import UserError

class LibraryIssue(models.Model):
    _name = "library.issue"
    _description = "Library Book Issue"
    _order = "issue_date desc"

    # Issue Reference
    name = fields.Char(
        string="Issue Reference",
        required=True,
        copy=False,
        readonly=True,
        default="New"
    )

    # Workflow State
    state = fields.Selection([
        ('draft', 'Draft'),
        ('issued', 'Issued'),
        ('returned', 'Returned'),
        ('cancelled', 'Cancelled'),
    ], string="Status", default="draft", required=True)

    # Dates
    issue_date = fields.Date(
        string="Issue Date",
        default=fields.Date.today
    )

    due_date = fields.Date(
        string="Due Date"
    )

    return_date = fields.Date(
        string="Return Date"
    )

    # Relations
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

    # Fine Configuration
    fine_per_day = fields.Float(
        string="Fine Per Day",
        default=5.0
    )

    # Computed Fields
    overdue_days = fields.Integer(
        string="Overdue Days",
        compute="_compute_fine",
        store=True
    )

    fine_amount = fields.Float(
        string="Fine Amount",
        compute="_compute_fine",
        store=True
    )

    
    @api.depends(
        "due_date",
        "return_date",
        "fine_per_day",
        "state"
    )
    def _compute_fine(self):

        today = fields.Date.today()

        for record in self:

            record.overdue_days = 0
            record.fine_amount = 0.0

            if not record.due_date:
                continue

            # If book is returned, calculate using return date
            if record.return_date:
                calculation_date = record.return_date

            # If not returned, calculate using today's date
            else:
                calculation_date = today

            # Calculate overdue days
            if calculation_date > record.due_date:

                overdue_days = (
                    calculation_date - record.due_date
                ).days

                record.overdue_days = overdue_days

                record.fine_amount = (
                    overdue_days * record.fine_per_day
                )

    
    def action_issue(self):
     template = self.env.ref(
        'library_management.email_template_issue_confirmation',
        raise_if_not_found=False
    )

     for record in self:
        if record.state != 'draft':
            continue

        if record.book_id.available_copies <= 0:
          raise UserError(
                "This book is not currently available."
            )

        record.write({
            'state': 'issued'
        })

        record.book_id.available_copies -= 1

        if record.member_id.email and template:
            template.send_mail(
                record.id,
                force_send=False
            )

    

    
    def action_return(self):
        Fine = self.env['library.fine']
        Reservation = self.env['library.reservation']
        today = fields.Date.today()

        for record in self:

            # Update issue status
            record.write({
                'state': 'returned',
                'return_date': today,
            })

            # Increase available copies
            record.book_id.available_copies += 1

            # Check waiting reservations
            waiting_reservation = Reservation.search([
                ('book_id', '=', record.book_id.id),
                ('state', '=', 'waiting'),
            ], order='reservation_date asc, id asc', limit=1)

            if waiting_reservation:
                waiting_reservation.state = 'reserved'

                template = self.env.ref(
                    'library_management.email_template_reservation_available',
                    raise_if_not_found=False
                )

                if waiting_reservation.member_id.email and template:
                    template.send_mail(
                        waiting_reservation.id,
                        force_send=False
                    )

            # Check whether due date exists
            if not record.due_date:
                continue

            # Calculate overdue days
            overdue_days = (today - record.due_date).days

            # Generate fine only if book is returned late
            if overdue_days > 0:

                fine_amount = overdue_days * record.fine_per_day

                # Check existing fine for this issue
                existing_fine = Fine.search([
                    ('issue_id', '=', record.id)
                ], limit=1)

                fine_values = {
                    'member_id': record.member_id.id,
                    'book_id': record.book_id.id,
                    'issue_id': record.id,
                    'fine_date': today,
                    'fine_amount': fine_amount,
                    'state': 'unpaid',
                }

                if existing_fine:
                    existing_fine.write(fine_values)

                else:
                    fine_values['name'] = 'FINE/' + record.name
                    Fine.create(fine_values)



    def action_cancel(self):
        for record in self:
            record.state = 'cancelled'
