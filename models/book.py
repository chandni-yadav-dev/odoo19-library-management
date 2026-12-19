from odoo import models, fields , api
# pyrefly: ignore[missing-import]
from odoo.exceptions import ValidationError


class LibraryBook(models.Model):
    _name = "library.book"
    _description = "Library Book"

    name = fields.Char(string="Book Title",required=True)
    isbn = fields.Char(string="ISBN")
    barcode = fields.Char(string="Barcode")

    barcode_image = fields.Binary(
    string="Barcode Image",
    compute="_compute_barcode_image",
    store=True)

    @api.depends('barcode')
    def _compute_barcode_image(self):  
     import base64
     from io import BytesIO
     import barcode
     from barcode.writer import ImageWriter

     for record in self:
        if record.barcode:
            barcode_class = barcode.get_barcode_class('code128')

            buffer = BytesIO()

            barcode_class(
                record.barcode,
                writer=ImageWriter()
            ).write(buffer)

            record.barcode_image = base64.b64encode(
                buffer.getvalue()
            )
        else:
         record.barcode_image = False
        record.barcode_image = base64.b64encode(
    buffer.getvalue()
    )
        print(
             "BARCODE IMAGE GENERATED:",
                 record.name,
             len(record.barcode_image or b'')
           )


    @api.model_create_multi
    def create(self, vals_list):
        for vals in vals_list:
            if not vals.get('barcode'):
                vals['barcode'] = self.env['ir.sequence'].next_by_code(
                    'library.book.barcode'
                )
        return super().create(vals_list)

    
    def action_generate_barcode(self):
        for record in self:
            if not record.barcode:
                record.barcode = self.env[
                    'ir.sequence'
                ].next_by_code('library.book.barcode')

        return {
            'type': 'ir.actions.client',
            'tag': 'display_notification',
            'params': {
                'title': 'Success',
                'message': 'Barcode generated successfully!',
                'type': 'success',
                'sticky': False,
            }
        }
    def action_regenerate_barcode_image(self):
     self._compute_barcode_image()
 
     return {
        'type': 'ir.actions.client',
        'tag': 'display_notification',
        'params': {
            'title': 'Success',
            'message': 'Barcode images regenerated successfully!',
            'type': 'success',
            'sticky': False,
        }
    }



    cover_image = fields.Image(
        string="Cover Image"
        )

    @api.constrains('cover_image')
    def _check_cover_image(self):
        for record in self:
            if record.cover_image:
                try:
                    import base64
                    import io
                    from PIL import Image

                    image_data = base64.b64decode(
                        record.cover_image
                    )

                    image = Image.open(
                        io.BytesIO(image_data)
                    )

                    if image.format not in [
                        'JPEG', 'PNG', 'WEBP'
                    ]:
                        raise ValidationError(
                            "Only JPG, JPEG, PNG and WEBP "
                            "images are allowed for book covers."
                        )

                    image.verify()

                except ValidationError:
                    raise

                except Exception:
                    raise ValidationError(
                        "Invalid image file. Please upload "
                        "a valid JPG, PNG or WEBP image."
                    )

    edition = fields.Char(string="Edition")
    price = fields.Float(string="Price")
    quantity = fields.Integer(string="Quantity")
    available_copies = fields.Integer(string="Available Copies")

    status = fields.Selection([
        ('available','Available'),
        ('issued','Issued'),
        ('reserved','Reserved'),
        ('lost','Lost'),
        ('damaged','Damaged'),
    ],string ="Status",default="available")
  
    description = fields.Text(string="Description")

    author_id = fields.Many2one("library.author",string="Author")
    publisher_id = fields.Many2one("library.publisher",string="Publisher")
    category_id = fields.Many2one("library.category",string="Category")
    language_id = fields.Many2one("library.language",string="Language")
    shelf_id = fields.Many2one("library.shelf",string="Shelf")

    active = fields.Boolean(default=True)