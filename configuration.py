# The COPYRIGHT file at the top level of this repository contains the full
# copyright notices and license terms.
from trytond.model import ModelSQL, ModelView, Unique, fields
from trytond.pool import Pool, PoolMeta
from trytond.pyson import Eval
from trytond.transaction import Transaction
from trytond.modules.company.model import CompanyValueMixin


class AccountConfiguration(metaclass=PoolMeta):
    __name__ = 'account.configuration'

    invoice_action_report = fields.MultiValue(fields.Many2One(
            'ir.action.report', 'Invoice Report Template',
            help='Default report used when creat new invoice'))

    shared_invoice_reports = fields.One2Many(
        'account.configuration.invoice_report', 'configuration',
        'Shared Invoice Report Templates')

    @classmethod
    def multivalue_model(cls, field):
        pool = Pool()
        if field == 'invoice_action_report':
            return pool.get('account.configuration.company')
        return super().multivalue_model(field)


class ConfigurationInvoiceReport(ModelSQL, ModelView):
    'Shared Invoice Report Template'
    __name__ = 'account.configuration.invoice_report'

    configuration = fields.Many2One('account.configuration', 'Configuration',
        required=True, ondelete='CASCADE', context={'company': Eval('company')})
    company = fields.Many2One('company.company', 'Company', required=True,
        ondelete='CASCADE')
    report = fields.Many2One('ir.action.report', 'Report', required=True,
        domain=[('model', '=', 'account.invoice')], ondelete='CASCADE')

    @classmethod
    def __setup__(cls):
        super().__setup__()
        table = cls.__table__()
        cls._sql_constraints += [
            ('company_report_uniq', Unique(table, table.company, table.report),
                'account_invoice_alternative_reports.msg_company_report_uniq'),
            ]

    @staticmethod
    def default_company():
        return Transaction().context.get('company')

    def get_rec_name(self, name):
        if self.report:
            return self.report.rec_name
        return super().get_rec_name(name)

    @classmethod
    def search_rec_name(cls, name, clause):
        return [('report.rec_name', *clause[1:])]


class AccountConfigurationCompany(ModelSQL, CompanyValueMixin):
    'Account Configuration per Company'
    __name__ = 'account.configuration.company'

    invoice_action_report = fields.Many2One(
        'ir.action.report', 'Invoice Report Template')
