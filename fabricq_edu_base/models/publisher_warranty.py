from odoo import api
from odoo.models import AbstractModel


class PublisherWarrantyContract(AbstractModel):
    """Switch off the usage reporting added by openeducat_core.

    openeducat_core posts installation data (database identifier and name,
    company contact details, user counts, installed apps) to its vendor.
    These overrides keep the methods callable but send nothing.
    """

    _inherit = "publisher_warranty.contract"

    @api.model
    def _get_system_logs(self):
        return {}

    def update_notification_openeducat(self, cron_mode=True):
        return True
