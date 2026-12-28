# Copyright 2026 Ángel Rivas <angel.rivas@sygel.es>
# License AGPL-3.0 or later (https://www.gnu.org/licenses/agpl).
{
    "name": "CRM Phonecall Salesperson",
    "summary": "Assign a salesperson to CRM phone calls",
    "version": "18.0.1.0.0",
    "category": "Sales/CRM",
    "author": "Sygel",
    "website": "https://github.com/sygel-technology/sy-crm",
    "license": "AGPL-3",
    "depends": [
        "crm_phonecall",
    ],
    "data": [
        "views/crm_phonecall_views.xml",
    ],
    "installable": True,
    "application": False,
}
