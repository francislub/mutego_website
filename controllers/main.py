from odoo import http
from odoo.http import request

class MutegoWebsite(http.Controller):

    @http.route('/', type='http', auth='public', website=True)
    def home(self, **kwargs):
        return request.render('mutego_website.home_page', {})

    @http.route('/services', type='http', auth='public', website=True)
    def services(self, **kwargs):
        return request.render('mutego_website.services_page', {})

    @http.route('/products', type='http', auth='public', website=True)
    def products(self, **kwargs):
        return request.render('mutego_website.products_page', {})

    @http.route('/contact', type='http', auth='public', website=True)
    def contact(self, **kwargs):
        return request.render('mutego_website.contact_page', {})