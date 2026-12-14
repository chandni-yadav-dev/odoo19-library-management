from odoo import models, fields , api
# pyrefly: ignore[missing-import]
from odoo.exceptions import ValidationError


class LibraryMember(models.Model):
    _name = "library.member"
    _description = "Library Member"
    _order = "name"

    # Basic Information
    name = fields.Char(
        string="Member Name",
        required=True
    )

    member_type = fields.Selection([
        ('student', 'Student'),
        ('faculty', 'Faculty'),
        ('staff', 'Staff'),
    ], string="Member Type", required=True)

    membership_number = fields.Char(
        string="Membership Number",
        required=True,
        copy=False
    )

    expiry_date = fields.Date(
        string="Membership Expiry"
    )

    photo = fields.Image(
        string="Photo"
    )

    @api.constrains('photo')
    def _check_member_photo(self):
     for record in self:
        if record.photo:
            try:
                import base64
                import io
                from PIL import Image

                image_data = base64.b64decode(
                    record.photo
                )

                image = Image.open(
                    io.BytesIO(image_data)
                )

                if image.format not in [
                    'JPEG', 'PNG', 'WEBP'
                ]:
                    raise ValidationError(
                        "Only JPG, JPEG, PNG and WEBP "
                        "images are allowed for member photos."
                    )

                image.verify()

            except ValidationError:
                raise

            except Exception:
                raise ValidationError(
                    "Invalid image file. Please upload "
                    "a valid JPG, PNG or WEBP image."
                )


    # Contact Information
    address = fields.Text(
        string="Address"
    )

    email = fields.Char(
        string="Email"
    )

    active = fields.Boolean(
        string="Active",
        default=True
    )

    def action_view_issued_books(self):
     self.ensure_one()

     return {
        'type': 'ir.actions.act_window',
        'name': 'Issued Books',
        'res_model': 'library.issue',
        'view_mode': 'list,form',
        'domain': [
            ('member_id', '=', self.id),
            ('state', '=', 'issued')
        ],
        'context': {
            'default_member_id': self.id,
        },
    }


    def action_view_reservations(self):
     self.ensure_one()

     return {
        'type': 'ir.actions.act_window',
        'name': 'Reservations',
        'res_model': 'library.reservation',
        'view_mode': 'list,form',
        'domain': [
            ('member_id', '=', self.id)
        ],
        'context': {
            'default_member_id': self.id,
        },
    }


    def action_view_history(self):
     self.ensure_one()

     return {
        'type': 'ir.actions.act_window',
        'name': 'Issue History',
        'res_model': 'library.issue',
        'view_mode': 'list,form',
        'domain': [
            ('member_id', '=', self.id)
        ],
        'context': {
            'default_member_id': self.id,
        },
    }

    issued_book_count = fields.Integer(
    string="Issued Books",
    compute="_compute_member_counts"
)

    reservation_count = fields.Integer(
    string="Reservations",
    compute="_compute_member_counts"
)

    history_count = fields.Integer(
    string="History",
    compute="_compute_member_counts"
)

    def _compute_member_counts(self):

     Issue = self.env['library.issue']
     Reservation = self.env['library.reservation']
 
     for record in self:

        record.issued_book_count = Issue.search_count([
            ('member_id', '=', record.id),
            ('state', '=', 'issued')
        ])

        record.reservation_count = Reservation.search_count([
            ('member_id', '=', record.id)
        ])

        record.history_count = Issue.search_count([
            ('member_id', '=', record.id)
        ])

    fine_count = fields.Integer(
    string="Fine Records",
    compute="_compute_fine_count"
)

    def _compute_fine_count(self):
     for record in self:
        record.fine_count = self.env[
            'library.fine'
        ].search_count([
            ('member_id', '=', record.id)
        ])

    def action_view_fines(self):
     self.ensure_one()

     return {
        'type': 'ir.actions.act_window',
        'name': 'Fine Records',
        'res_model': 'library.fine',
        'view_mode': 'list,form',
        'domain': [
            ('member_id', '=', self.id)
        ],
        'context': {
            'default_member_id': self.id,
        },
    }

