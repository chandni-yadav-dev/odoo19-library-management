{
  'name': 'Library Management',
    'version': '19.0.1.0.0',
    'category': 'Education',
    'summary': 'Library Management System',
    'description':"""
    Manage library books,members and book issuing.
    """,
    'author':'Chandni',
    'website':'https://www.books.com',
    'license': 'LGPL-3',
    'depends': ['base','web', 'mail',],
    'data':[  

    # Security
    'security/security.xml',
    'security/ir.model.access.csv',

    # Barcode sequence
    'data/barcode_sequence.xml',

    # Reports
    'report/fine_receipt.xml',
    'report/issue_receipt.xml',
    'report/return_receipt.xml',
    'report/book_report.xml',
    'report/member_report.xml',
    'report/issue_report.xml',

    # New barcode report
    'report/book_barcode_report.xml',

    # Email templates and scheduled actions
    'data/email_template.xml',
    'data/ir_cron.xml',

    # Views
    'views/book_views.xml',
    'views/member.xml',
    'views/issue.xml',
    'views/reservation.xml',
    'views/fine.xml',
    'views/dashboard_view.xml',
],
  'assets': {
    'web.assets_backend': [
        'library_management/static/src/js/dashboard.js',
        'library_management/static/src/xml/dashboard.xml',
    ],
},
  
    
    'installable': True,
    'application': True,

}