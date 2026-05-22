from odoo import models, fields, api


class UassStudent(models.Model):
    _name = 'uass.student'
    _description = 'UASS Student'

    name = fields.Char(
        string='Student Name',
        required=True
    )

    course_id = fields.Many2one(
        'uass.course',
        string='Course',
        required=True
    )

    admission_franchise_id = fields.Many2one(
        'uass.franchise',
        string='Admission Franchise'
    )

    computed_franchise_id = fields.Many2one(
        'uass.franchise',
        string='Computed Franchise',
        compute='_compute_franchise',
        store=True
    )

    @api.depends(
        'course_id',
        'course_id.parent_id',
        'course_id.parent_id.franchise_id',
        'course_id.franchise_id',
        'admission_franchise_id'
    )
    def _compute_franchise(self):

        for record in self:

            franchise = False

            if (
                record.course_id
                and record.course_id.parent_id
                and record.course_id.parent_id.franchise_id
            ):

                franchise = record.course_id.parent_id.franchise_id

            elif (
                record.course_id
                and record.course_id.franchise_id
            ):

                franchise = record.course_id.franchise_id

            elif record.admission_franchise_id:

                franchise = record.admission_franchise_id

            record.computed_franchise_id = franchise
