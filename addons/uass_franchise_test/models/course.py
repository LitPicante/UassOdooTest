from odoo import models, fields


class UassCourse(models.Model):
    _name = 'uass.course'
    _description = 'UASS Course'

    name = fields.Char(
        string='Name',
        required=True
    )

    parent_id = fields.Many2one(
        'uass.course',
        string='Parent Course'
    )

    franchise_id = fields.Many2one(
        'uass.franchise',
        string='Franchise'
    )
