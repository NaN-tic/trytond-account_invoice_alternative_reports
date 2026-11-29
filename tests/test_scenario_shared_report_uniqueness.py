import unittest

from proteus import Model
from trytond.model.exceptions import SQLConstraintError
from trytond.modules.company.tests.tools import create_company, get_company
from trytond.tests.test_tryton import drop_db
from trytond.tests.tools import activate_modules


class TestSharedReportUniqueness(unittest.TestCase):

    def setUp(self):
        drop_db()
        super().setUp()

    def tearDown(self):
        drop_db()
        super().tearDown()

    def test(self):
        config = activate_modules('account_invoice_alternative_reports')
        create_company()
        company = get_company()
        Configuration = Model.get('account.configuration')
        ActionReport = Model.get('ir.action.report')
        report, = ActionReport.find([('model', '=', 'account.invoice')])
        settings = Configuration(1)
        settings.shared_invoice_reports.new(report=report)
        settings.save()

        settings.shared_invoice_reports.new(report=report)
        with self.assertRaises(SQLConstraintError):
            settings.save()

        Party = Model.get('party.party')
        party = Party(name='Second Company')
        party.save()
        create_company(party=party)
        Company = Model.get('company.company')
        other, = Company.find([('party', '=', party.id)])
        user = Model.get('res.user')(config.user)
        user.companies.append(other)
        user.company_filter = 'all'
        user.save()

        settings = Configuration(1)
        settings.shared_invoice_reports.new(company=other, report=report)
        settings.save()
        settings.reload()
        self.assertCountEqual([line.company for line in
                settings.shared_invoice_reports if line.report == report],
            [company, other])
