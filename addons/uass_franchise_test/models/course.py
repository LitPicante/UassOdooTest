from odoo import models, fields, api
from odoo.exceptions import ValidationError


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

    child_ids = fields.One2many(
    'uass.course',
    'parent_id',
    string='Child Courses'
    )

    franchise_id = fields.Many2one(
        'uass.franchise',
        string='Franchise'
    )

    @api.constrains('parent_id')
    def _check_parent_course(self):
        for record in self:
            if record.parent_id == record:
                raise ValidationError(
                    'A course cannot be its own parent.'
                )

            if (
                record.parent_id
                and record.parent_id.parent_id
            ):
                raise ValidationError(
                    'Only one hierarchy level is allowed.'
                )
