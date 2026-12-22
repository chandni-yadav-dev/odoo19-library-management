/** @odoo-module **/

import { Component, onWillStart, useState } from "@odoo/owl";
import { registry } from "@web/core/registry";
import { useService } from "@web/core/utils/hooks";

class LibraryDashboard extends Component {

    static template = "library_management.Dashboard";

    setup() {
        this.orm = useService("orm");

        this.state = useState({
            loading: false,
            data: {
                total_books: 0,
                available_books: 0,
                issued_books: 0,
                overdue_books: 0,
                fine_revenue: 0,
                monthly_issues: [],
                popular_books: [],
                top_readers: [],
            },
        });

        onWillStart(() => this.loadDashboardData());
    }

    async loadDashboardData() {
        this.state.loading = true;

        try {
            const data = await this.orm.call(
                "library.dashboard",
                "get_dashboard_data",
                []
            );

            const monthly = data.monthly_issues || [];

            const maxCount = Math.max(
                ...monthly.map(item => item.count),
                1
            );

            data.monthly_issues = monthly.map(item => ({
                ...item,
                percentage: item.count
                    ? Math.max((item.count / maxCount) * 100, 2)
                    : 0,
            }));

            this.state.data = data;

        } finally {
            this.state.loading = false;
        }
    }

}

registry.category("actions").add(
    "library_management.dashboard",
    LibraryDashboard
);
