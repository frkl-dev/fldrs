# defaults.py
#
# Copyright (c) 2026 Markus Binsteiner
# All rights reserved.
#
# SPDX-License-Identifier: AGPL-3.0-only
#
# This program is free software: you can redistribute it and/or modify it
# under the terms of the GNU Affero General Public License as published by
# the Free Software Foundation, version 3.
#
# This program is distributed in the hope that it will be useful, but
# WITHOUT ANY WARRANTY; without even the implied warranty of
# MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU Affero
# General Public License for more details.
#
# You should have received a copy of the GNU Affero General Public License
# along with this program. If not, see <https://www.gnu.org/licenses/>.

import os
import sys

if getattr(sys, "oxidized", False):
    PACKAGE_MODULE_BASE_FOLDER = "xxx"
    raise NotImplementedError()
elif not hasattr(sys, "_MEIPASS"):
    PACKAGE_MODULE_BASE_FOLDER = os.path.dirname(__file__)
else:
    PACKAGE_MODULE_BASE_FOLDER = os.path.join(sys._MEIPASS, "fldrs")

RESOURCES_FOLDER = os.path.join(PACKAGE_MODULE_BASE_FOLDER, "resources")
