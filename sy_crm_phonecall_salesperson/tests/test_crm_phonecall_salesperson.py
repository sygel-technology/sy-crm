# Copyright 2026 Ángel Rivas <angel.rivas@sygel.es>
# License AGPL-3.0 or later (https://www.gnu.org/licenses/agpl).

from odoo.tests import TransactionCase


class TestCrmPhonecallSalesperson(TransactionCase):
    @classmethod
    def setUpClass(cls):
        super().setUpClass()

        cls.salesperson = cls.env.ref("base.user_admin")
        cls.other_salesperson = cls.env.ref("base.user_demo")
        cls.partner = cls.env["res.partner"].create(
            {
                "name": "Test Partner",
                "user_id": cls.salesperson.id,
            }
        )
        cls.other_partner = cls.env["res.partner"].create(
            {
                "name": "Other Test Partner",
                "user_id": cls.other_salesperson.id,
            }
        )
        cls.partner_without_salesperson = cls.env["res.partner"].create(
            {
                "name": "Partner Without Salesperson",
                "user_id": False,
            }
        )

    def _create_phonecall(self, **values):
        vals = {
            "name": "Test Phonecall",
            "partner_id": self.partner.id,
        }
        vals.update(values)
        if "summary_id" in self.env["crm.phonecall"]._fields:
            summary = self.env["crm.phonecall.summary"].create(
                {"name": vals.pop("name")}
            )
            vals["summary_id"] = summary.id
        return self.env["crm.phonecall"].create(vals)

    def test_salesperson_from_partner(self):
        phonecall = self._create_phonecall()
        self.assertEqual(phonecall.salesperson_id, self.salesperson)

    def test_salesperson_without_partner(self):
        phonecall = self._create_phonecall(partner_id=False)
        self.assertFalse(phonecall.salesperson_id)

    def test_salesperson_manual_change(self):
        phonecall = self._create_phonecall()
        phonecall.salesperson_id = self.other_salesperson
        self.assertEqual(phonecall.salesperson_id, self.other_salesperson)
        self.assertEqual(self.partner.user_id, self.salesperson)

    def test_salesperson_change_partner(self):
        phonecall = self._create_phonecall()
        phonecall.partner_id = self.other_partner
        self.assertEqual(phonecall.salesperson_id, self.other_salesperson)

    def test_partner_without_salesperson(self):
        phonecall = self._create_phonecall()
        phonecall.partner_id = self.partner_without_salesperson
        self.assertFalse(phonecall.salesperson_id)

    def test_partner_salesperson_change(self):
        phonecall = self._create_phonecall()
        self.assertEqual(phonecall.salesperson_id, self.salesperson)
        self.partner.user_id = self.other_salesperson
        self.assertEqual(phonecall.salesperson_id, self.salesperson)
        self.assertEqual(self.partner.user_id, self.other_salesperson)

    def test_salesperson_copy(self):
        phonecall = self._create_phonecall()
        phonecall.salesperson_id = self.other_salesperson
        copied_phonecall = phonecall.copy()
        self.assertEqual(
            copied_phonecall.salesperson_id,
            self.other_salesperson,
        )

    def test_salesperson_convert_to_opportunity(self):
        phonecall = self._create_phonecall()
        phonecall.salesperson_id = self.other_salesperson
        phonecall.action_button_convert2opportunity()
        self.assertTrue(phonecall.opportunity_id)
        self.assertEqual(
            phonecall.opportunity_id.user_id,
            self.other_salesperson,
        )
        self.assertEqual(self.partner.user_id, self.salesperson)
