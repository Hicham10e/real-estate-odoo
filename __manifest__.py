{
    'name': 'Real Estate App',
    'version': '1.0',
    'author': 'Hicham',
    'depends': ['base','sale' ,'mail'],
    'data': [
            'security/ir.model.access.csv',
            'views/base_menu.xml',
            'views/property_view.xml',
            'views/owner_view.xml',
            'views/sale_order_view.xml',
            'views/building_view.xml',
            'reports/property_report_view.xml',
          ],
    'assets': {
        'web.assets_backend': ['app-one/static/src/css/index.css'],
    },
    'installable': True,
    'application': True,
}