from odoo import models, fields, api, _


class ProductTemplate(models.Model):
    _inherit = 'product.template'

    hs_code = fields.Char(string="HS Code")
    manufacturer_id = fields.Many2one('res.partner', string="Manufacturer")
    shelf_life_id = fields.Many2one('product.shelf.life', string='Shelf Life')
