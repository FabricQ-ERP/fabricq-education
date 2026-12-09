# FabricQ Education

Study administration for colleges and universities on the FabricQ platform.

Part of [FabricQ](https://github.com/FabricQ-ERP/fabricq), an open-source ERP distribution built on the unmodified Odoo Community 19.0 core. FabricQ Education builds on the OpenEduCat Community modules ([FabricQ-ERP/openeducat_erp](https://github.com/FabricQ-ERP/openeducat_erp), a fork of [openeducat/openeducat_erp](https://github.com/openeducat/openeducat_erp) tracked unmodified on branch `19.0`). Everything FabricQ adds is a separate module.

## Modules

| Module | Name | Scope | Status |
| --- | --- | --- | --- |
| `fabricq_edu_base` | Education base | Shared base for the education modules. Switches off the usage reporting that `openeducat_core` sends to its vendor. | In development |

## What `fabricq_edu_base` changes

`openeducat_core` 19.0 reports installation data to `srv.openeducat.org` once a day: database identifier and name, company name, e-mail and phone, base URL, user counts and the list of installed apps. `fabricq_edu_base` deactivates that scheduled action and replaces the reporting methods so that no request is sent. The upstream code is not modified.

Odoo's own update notification (module `mail`) is part of the Odoo Community core and is not changed by this module.

## Installation

1. Install Odoo Community 19.0 (official [odoo/odoo](https://github.com/odoo/odoo), branch `19.0`).
2. Add [FabricQ-ERP/openeducat_erp](https://github.com/FabricQ-ERP/openeducat_erp) (branch `19.0`) and this repository to the Odoo `--addons-path`.
3. Install `fabricq_edu_base` from Apps. It installs `openeducat_core` as a dependency.

## Licence

LGPL-3.0. Odoo is a trademark of Odoo S.A.; OpenEduCat is a product of OpenEduCat Inc. FabricQ is not affiliated with either.
