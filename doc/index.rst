Account Invoice Alternative Reports
===================================

Allow to define alternative reports for Invoices by party.

Add a new field in Invoice to select the report to use.

In Accounting Configuration, add shared invoice report templates for each
company. On a draft invoice, the user can choose the default report, a shared
report for the invoice's company, or an alternative report for its party.
Shared templates do not change the automatic selection described below.

If the party doesn't have any alternative report, the default report is used.

If the party has one (and only one) alternative report, it's used by default.

If th party has more than one alternative report, the invoice's field is empty
to force the user to choose one manually (the field is required to confirm the
invoice).

