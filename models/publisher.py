from odoo import models, fields

class LibraryPublisher(models.Model):
    _name = "library.publisher"
    _description = "Library Publisher"

    name = fields.Char(required=True)
    email = fields.Text()
    phone = fields.Char()