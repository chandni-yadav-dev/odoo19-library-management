from odoo import models, fields, api


class LibraryDashboard(models.Model):
    _name = "library.dashboard"
    _description = "Library Dashboard"

    @api.model
    def get_dashboard_data(self):

        Book = self.env['library.book']
        Issue = self.env['library.issue']
        Fine = self.env['library.fine']

        today = fields.Date.today()

        
        total_books = sum(Book.search([]).mapped('quantity'))

        
        available_books = sum(
            Book.search([]).mapped('available_copies')
        )

        
        issued_books = Issue.search_count([
            ('state', '=', 'issued')
        ])

    
        overdue_books = Issue.search_count([
            ('state', '=', 'issued'),
            ('due_date', '<', today)
        ])

        
        fine_revenue = sum(
            Fine.search([
                ('state', '=', 'paid')
            ]).mapped('fine_amount')
        )

        from collections import Counter
        from datetime import date
        from dateutil.relativedelta import relativedelta

        
        issue_records = Issue.search([
            ('state', 'in', ['issued', 'returned'])
        ])

        
        monthly_issues = Counter()

        today_date = date.today()
        for i in range(5, -1, -1):
            month_date = today_date.replace(day=1) - relativedelta(months=i)
            month_key = month_date.strftime('%Y-%m')
            monthly_issues[month_key] = 0

        for issue in issue_records:
            if issue.issue_date:
                month_key = issue.issue_date.strftime('%Y-%m')
                if month_key in monthly_issues:
                    monthly_issues[month_key] += 1

        
        book_counts = Counter(
            issue.book_id.display_name
            for issue in issue_records
            if issue.book_id
        )

        popular_books = [
            {'name': name, 'count': count}
            for name, count in book_counts.most_common(5)
        ]

        
        reader_counts = Counter(
            issue.member_id.display_name
            for issue in issue_records
            if issue.member_id
        )

        top_readers = [
            {'name': name, 'count': count}
            for name, count in reader_counts.most_common(5)
        ]

        return {
            'total_books': total_books,
            'available_books': available_books,
            'issued_books': issued_books,
            'overdue_books': overdue_books,
            'fine_revenue': fine_revenue,

            'monthly_issues': [
                {'month': month, 'count': count}
                for month, count in monthly_issues.items()
            ],
            'popular_books': popular_books,
            'top_readers': top_readers,
        }

