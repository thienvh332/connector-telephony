# Copyright 2025
# License AGPL-3.0 or later (https://www.gnu.org/licenses/agpl)

import logging

from openupgradelib import openupgrade

from odoo import SUPERUSER_ID, api

logger = logging.getLogger(__name__)


def post_init_hook(env):
    if not openupgrade.table_exists(env.cr, "twilio_phone_number"):
        return

    env = api.Environment(env.cr, SUPERUSER_ID, {})

    query = """
    SELECT state, latest_version FROM ir_module_module WHERE name = 'sms_twilio'
    """
    env.cr.execute(query)
    result = env.cr.fetchone()
    if result[0] == "installed" and result[1] >= "18.0.1.0.0":
        logger.info("Skipping post init hook for sms_twilio")
        return

    model_renames = [("twilio.phone.number", "twilio.oca.hone.number")]
    openupgrade.rename_models(env.cr, model_renames)

    table_renames = [("twilio_phone_number", "twilio_oca_phone_number")]
    openupgrade.rename_tables(env.cr, table_renames)

    module_renames = [("sms_twilio", "sms_twilio_oca")]
    openupgrade.update_module_names(env.cr, module_renames)
