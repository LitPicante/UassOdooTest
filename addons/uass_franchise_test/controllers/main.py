import json

from odoo import http
from odoo.http import request


class UassStudentController(http.Controller):

    @http.route(
        '/uass/test/students',
        type='http',
        auth='public',
        methods=['GET'],
        csrf=False
    )
    def get_students(self):

        students = request.env['uass.student'].sudo().search([])

        result = []

        for student in students:

            result.append({
                'id': student.id,
                'student_name': student.name,
                'course_name': (
                    student.course_id.name
                    if student.course_id
                    else None
                ),
                'computed_franchise_name': (
                    student.computed_franchise_id.name
                    if student.computed_franchise_id
                    else None
                ),
            })

        return request.make_response(
            json.dumps(
             result,
             indent=4,
             ensure_ascii=False
            ),
            headers=[
                ('Content-Type', 'application/json; charset=utf-8')
            ])