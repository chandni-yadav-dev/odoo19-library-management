from odoo import models, fields

class LibraryShelf(models.Model):
    _name = "library.shelf"
    _description = "Library Shelf"

    name = fields.Char(required=True)
    location = fields.Char()
