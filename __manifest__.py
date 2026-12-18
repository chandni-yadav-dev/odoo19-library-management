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

       'report/fine_receipt.xml',
       'report/issue_receipt.xml',
       'report/return_receipt.xml',


        "views/book_views.xml",
        "views/member.xml",
        "views/issue.xml",
        "views/reservation.xml",
        "views/fine.xml",
        "security/security.xml",
        "security/ir.model.access.csv",

        "report/book_report.xml",
        "report/member_report.xml",
        "report/issue_report.xml",

        'data/barcode_sequence.xml',
        'data/email_template.xml',
        'data/ir_cron.xml',


    ],
    'installable': True,
    'application': True,

}