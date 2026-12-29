# Copyright 2026 Ángel Rivas <angel.rivas@sygel.es>
# License AGPL-3.0 or later (https://www.gnu.org/licenses/agpl).

from odoo import api, fields, models


class CrmPhonecall(models.Model):
    _inherit = "crm.phonecall"

    salesperson_id = fields.Many2one(
        comodel_name="res.users",
        compute="_compute_salesperson_id",
        store=True,
        readonly=False,
    )

    @api.depends("partner_id")
    def _compute_salesperson_id(self):
        for phonecall in self:
            phonecall.salesperson_id = phonecall.partner_id.user_id

    def _prepare_opportunity_vals(self):
        vals = super()._prepare_opportunity_vals()
        vals["user_id"] = self.salesperson_id.id
        return vals
