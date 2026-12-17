/** @odoo-module **/

import {TimeOffCard} from "@hr_holidays/dashboard/time_off_card";
import {formatFloatTime} from "@web/views/fields/formatters";
import {patch} from "@web/core/utils/patch";

patch(TimeOffCard.prototype, {
    /**
     * Format a duration in hours like "07:32" instead of "7.53".
     *
     * @param {number | false} value the value that should be formatted
     * @returns {String}
     */
    formatHours(value) {
        return formatFloatTime(value);
    },
});
