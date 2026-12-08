<div align="center">

# 📘 AA Memberaudit Doctrine Checker

**Doctrine skill checks for [Alliance Auth](https://gitlab.com/allianceauth/allianceauth), built on [Member Audit](https://gitlab.com/ErikKalkoken/aa-memberaudit).**
See which characters can fly which doctrines and exactly which skills are still missing, for yourself or for your whole corporation.

[![Release](https://img.shields.io/pypi/v/aa-memberaudit-dc?label=release)](https://pypi.org/project/aa-memberaudit-dc/)
[![Python](https://img.shields.io/pypi/pyversions/aa-memberaudit-dc)](https://pypi.org/project/aa-memberaudit-dc/)
[![Django](https://img.shields.io/pypi/frameworkversions/django/aa-memberaudit-dc.svg?label=django)](https://pypi.org/project/aa-memberaudit-dc/)
[![License](https://img.shields.io/github/license/geuthur/aa-memberaudit-dc)](LICENSE)
<br>
[![Checks](https://github.com/Geuthur/aa-memberaudit-dc/actions/workflows/autotester.yml/badge.svg)](https://github.com/Geuthur/aa-memberaudit-dc/actions/workflows/autotester.yml)
[![codecov](https://codecov.io/gh/Geuthur/aa-memberaudit-dc/graph/badge.svg?token=YfJSsDECUm)](https://codecov.io/gh/Geuthur/aa-memberaudit-dc)
[![pre-commit.ci status](https://results.pre-commit.ci/badge/github/Geuthur/aa-memberaudit-dc/master.svg)](https://results.pre-commit.ci/latest/github/Geuthur/aa-memberaudit-dc/master)
[![Translation status](https://weblate.geuthur.de/widget/allianceauth/aa-memberaudit-doctrine-checker/svg-badge.svg)](https://weblate.geuthur.de/engage/allianceauth/)

[Features](#-features) · [Screenshots](#-screenshots) · [Installation](#-installation) · [Permissions](#-permissions) · [Settings](#%EF%B8%8F-settings) · [Updating](#-updating) · [Translations](#-translations)

</div>

______________________________________________________________________

## ✨ Features

|     | Area                 | What you get                                                                                                                                    |
| :-: | :------------------- | :---------------------------------------------------------------------------------------------------------------------------------------------- |
| 🎯  | **Doctrines**        | Every active doctrine grouped by category, with the status of the selected character and its alts, the required skills and the missing skills   |
| 📋  | **Missing skills**   | Missing skills of a doctrine with trained and needed level, as a skill plan you can copy to the clipboard                                       |
| 🏢  | **Corporation**      | Audit of all members of a corporation against all doctrines, as badges or as a matrix, with search by character or alt name and category filter |
| 👥  | **Overview**         | Account overview of all visible accounts and corporation overview of all visible corporations with Member Audit characters                      |
| 🛠️  | **Manage doctrines** | Create, edit and delete doctrines from a pasted skill plan, with category, order weight and an active switch                                    |

**Everywhere**

- 🔐 Every page only shows the characters and corporations the user has access to
- 🧩 Skill plans can be pasted from the in-game skill plan format (plain `Skill Name Level` lines or the localized format)
- 🌍 Translated into several languages via Weblate

## 📸 Screenshots

<table>
  <tr>
    <td align="center"><img src="https://raw.githubusercontent.com/geuthur/aa-memberaudit-dc/master/madc/images/characters.png" alt="Characters" width="400"><br><b>Characters</b></td>
    <td align="center"><img src="https://raw.githubusercontent.com/geuthur/aa-memberaudit-dc/master/madc/images/missing.png" alt="Missing Skills" width="400"><br><b>Missing skills</b></td>
  </tr>
  <tr>
    <td align="center"><img src="https://raw.githubusercontent.com/geuthur/aa-memberaudit-dc/master/madc/images/doctrine.png" alt="Doctrine" width="400"><br><b>Doctrine</b></td>
    <td align="center"><img src="https://raw.githubusercontent.com/geuthur/aa-memberaudit-dc/master/madc/images/admin.png" alt="Administration" width="400"><br><b>Administration</b></td>
  </tr>
</table>

## 📦 Installation

> [!IMPORTANT]
> **Requirements:** Alliance Auth **5.5** or newer, Python 3.12 to 3.14 and [Member Audit](https://pypi.org/project/aa-memberaudit/) **3.16** or newer, installed and working.
> `django-eveuniverse`, `allianceauth-app-utils` and `django-ninja` are installed automatically.

### 1. Install the package

Activate the virtual environment of your Alliance Auth, then:

```shell
pip install aa-memberaudit-dc
```

### 2. Add the apps to `local.py`

```python
INSTALLED_APPS += [
    "eveuniverse",  # skip if already installed
    "memberaudit",  # skip if already installed
    "madc",
]
```

This app has no periodic tasks, so nothing is added to `CELERYBEAT_SCHEDULE`. It reads the skills Member Audit has already loaded.

### 3. Migrate and collect static files

```shell
python manage.py migrate madc
python manage.py collectstatic --noinput
```

### 4. Restart Alliance Auth

Restart your supervisor services (or containers) so the new app is loaded.

### 5. Give permissions and add doctrines

Give your members `madc.basic_access` (see [Permissions](#-permissions)). Then a user with `manage_access` creates the doctrines under **Manage → Add Doctrine** by pasting a skill plan.

<details>
<summary><b>Optional: own log file</b></summary>

Make sure Alliance Auth can write to the `log` folder.

```python
if "madc" in INSTALLED_APPS:
    LOGGING["handlers"]["madc_file"] = {
        "level": "INFO",
        "class": "logging.handlers.RotatingFileHandler",
        "filename": os.path.join(BASE_DIR, "log/madc.log"),
        "formatter": "verbose",
        "maxBytes": 1024 * 1024 * 5,
        "backupCount": 5,
    }
    LOGGING["loggers"]["extensions.madc"] = {
        "handlers": ["madc_file", "console", "extension_file"],
        "level": "DEBUG",
    }
```

</details>

## 🔐 Permissions

> [!NOTE]
> `basic_access` is required for every page and every API call of the app. The other permissions only widen what the user sees.

| Permission        | Who should get it      | Grants                                                                                                     |
| :---------------- | :--------------------- | :--------------------------------------------------------------------------------------------------------- |
| `basic_access`    | All members            | Use the app and see the doctrine status of their own characters                                            |
| `corp_access`     | Corporation leadership | See the characters and the Corporation Doctrines page of their own corporation                             |
| `alliance_access` | Alliance leadership    | See the characters and corporations of their own alliance                                                  |
| `manage_access`   | Doctrine managers      | Open **Manage** and create, edit and delete doctrines                                                      |
| `admin_access`    | Admins                 | Everything of `manage_access`, and see all characters and corporations (superusers see everything as well) |

## ⚙️ Settings

All settings are optional and go into `local.py`.

| Setting          | Default              | Description                 |
| :--------------- | :------------------- | :-------------------------- |
| `AA_DC_APP_NAME` | `"Doctrine Checker"` | Name of the app in the menu |

## 🔄 Updating

```shell
pip install -U aa-memberaudit-dc
python manage.py migrate madc
python manage.py collectstatic --noinput
```

Then restart Alliance Auth. Check the [CHANGELOG](CHANGELOG.md) for breaking changes first.

## 🌍 Translations

[![Translations](https://weblate.geuthur.de/widget/allianceauth/aa-memberaudit-doctrine-checker/multi-auto.svg)](https://weblate.geuthur.de/engage/allianceauth/)

Help translate AA Memberaudit Doctrine Checker into your language on [Weblate](https://weblate.geuthur.de/engage/allianceauth/).

## 🤝 Contributing

Bug reports and ideas are welcome in the [issues](https://github.com/Geuthur/aa-memberaudit-dc/issues). Before a pull request, please read the [contribution guidelines](CONTRIBUTING.md).

If you like the app, you can support it here:

[![ko-fi](https://ko-fi.com/img/githubbutton_sm.svg)](https://ko-fi.com/W7W810Q5J4)
