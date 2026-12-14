from odoo import models, fields

class LibraryLanguage(models.Model):
    _name = "library.language"
    _description = "Library Language"

    name = fields.Char(required=True)
    
    