{
    'name': "Mutego Distribution Website",
    'description': """Website for Mutego Distribution Company""",
    'author': 'Larks Tech Hub',
    'company': 'Larks Tech Hub',
    'maintainer': 'Larks Tech Hub',
    'website': "",
    "license": "",
    'version': '1.0',
    'category': 'Website',
    'summary': 'Website for Mutego Distribution Company',

    # ✅ Merged into a single depends list
    'depends': ['base', 'website', 'contacts', 'hr'],

    'data': [
        'views/menu.xml',
        'views/layout.xml',
        'views/home.xml',
        'views/services.xml',
        'views/products.xml',
        'views/contact.xml',
    ],
    'demo': [],
    'images': ['static/description/banner.gif'],
    'assets': {
        'web.assets_frontend': [
            'shining_website/static/src/css/style.css',
        ],
    },
    'installable': True,
    'application': True,
    'auto_install': False,
}