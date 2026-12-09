from unittest.mock import patch

from odoo.tests import TransactionCase, tagged


@tagged("post_install", "-at_install")
class TestNoReporting(TransactionCase):
    def test_cron_is_inactive(self):
        cron = self.env.ref(
            "openeducat_core.ir_cron_module_update_notification_openeducat"
        )
        self.assertFalse(cron.active)

    def test_methods_send_nothing(self):
        contract = self.env["publisher_warranty.contract"]
        with patch(
            "odoo.addons.openeducat_core.models.update.requests.post",
            side_effect=AssertionError("usage report was sent"),
        ) as post:
            self.assertEqual(contract._get_system_logs(), {})
            self.assertTrue(contract.update_notification_openeducat())
            self.assertTrue(contract.update_notification_openeducat(cron_mode=False))
        post.assert_not_called()
