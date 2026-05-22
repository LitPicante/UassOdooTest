from odoo import models, fields


class UassFranchise(models.Model):
    _name = 'uass.franchise'
    _description = 'UASS Franchise'

    name = fields.Char(
        string='Name',
        required=True
    )
