[![Home Assistant Marketplace](https://img.shields.io/badge/Marketplace-Install-18BCF2.svg?style=for-the-badge&logo=homeassistant&logoColor=white)](https://my.home-assistant.io/redirect/marketplace_repository/?owner=luuuis&repository=hass_omie&category=integration) [![GitHub release (latest by date)](https://img.shields.io/github/v/release/luuuis/hass_omie?label=Latest%20release&style=for-the-badge)](https://github.com/luuuis/hass_omie/releases) [![GitHub all releases](https://img.shields.io/github/downloads/luuuis/hass_omie/total?style=for-the-badge)](https://github.com/luuuis/hass_omie/releases)
<!-- ALL-CONTRIBUTORS-BADGE:START - Do not remove or modify this section -->
[![All Contributors](https://img.shields.io/badge/all_contributors-2-orange.svg?style=for-the-badge)](#contributors-)
<!-- ALL-CONTRIBUTORS-BADGE:END -->

# OMIE Home Assistant Integration

## Features

Pulls data from [OMIE](https://www.omie.es/en) into Home Assistant. OMIE is the nominated electricity market operator
(NEMO) for managing the Iberian Peninsula's day-ahead and intraday electricity markets.

💶 Follow the day-ahead [Spot prices](https://www.omie.es/en/spot-hoy) for 🇵🇹 and 🇪🇸.  
📈 Use sensor attributes to [graph prices throughout the day](https://github.com/luuuis/hass_omie/wiki/ApexChartsExamples).  
🧾 [Estimate your power bill](https://github.com/luuuis/hass_omie/wiki/Tarifários-Portugal) based on the spot prices.  
💡 [Check out our Wiki](https://github.com/luuuis/hass_omie/wiki) for examples!

<img alt="Screenshot of OMIE sensors" src="https://user-images.githubusercontent.com/161006/235292328-14b232dd-9d64-4030-a297-53e10a345cf1.jpg"  width="640"></img>  
<img alt="Screenshot of OMIE graphs using ApexCharts card" src="https://user-images.githubusercontent.com/161006/236689344-10f097c4-c47d-4833-b791-c4da7c188e6d.jpg" width="640"></img>

### Sensors

Provides the following sensors, whose state is the price for the current 15-minute period.

| Sensor                      | Unit  | Description                                                                     |
|-----------------------------|:-----:|---------------------------------------------------------------------------------|
| `sensor.omie_spot_price_es` | €/MWh | Current marginal price in Spain, set in the previous day's day-ahead market.    |
| `sensor.omie_spot_price_pt` | €/MWh | Current marginal price in Portugal, set in the previous day's day-ahead market. |

General notes regarding the sensors:

* Each sensor's attributes contain the 15-minute prices for today and tomorrow (`today_hours` and `tomorrow_hours`) and
  the daily averages (`today_average` and `tomorrow_average`).
* Tomorrow's prices are fetched from 13:30 CET, after OMIE publishes them.
* The `today_provisional` and `tomorrow_provisional` attributes are `true` while any of that day's prices are missing. OMIE
  days are in CET, so in Portugal the prices from 23:00 onwards are only known once the next day's are published.
* Unwanted sensors may be disabled in each sensor's Settings after installation.

<!-- ha-marketplace:exclude-start -->
## Installation

Install the integration from the [Marketplace](https://www.home-assistant.io/integrations/marketplace/), which is built
into Home Assistant 2026.11 and newer and replaces HACS.

[Open this integration in the Marketplace](https://my.home-assistant.io/redirect/marketplace_repository/?owner=luuuis&repository=hass_omie&category=integration) and select **Install**, or add it by hand:

1. Go to **Settings** > **Marketplace** and select **Add from link**.
1. Under **GitHub link**, enter `https://github.com/luuuis/hass_omie` and select **Add**. Home Assistant asks you to
   connect your GitHub account if you haven't already.
1. Open OMIE in the list and select **Install**.

If you installed the integration using HACS, updating to Home Assistant 2026.11 or newer moves it to the Marketplace.
There is no need to reinstall it.
<!-- ha-marketplace:exclude-end -->

## Configuration

Go to **Settings** > **Devices & services**, select **Add integration** and search for OMIE, or click the following
button.

[![Open your Home Assistant instance and start setting up a new integration.](https://my.home-assistant.io/badges/config_flow_start.svg)](https://my.home-assistant.io/redirect/config_flow_start/?domain=omie)

<!-- ha-marketplace:exclude-start -->
## Contributing

See [CONTRIBUTING.md](CONTRIBUTING.md) for how to set up a development environment and run the tests.

## Contributors

<!-- ALL-CONTRIBUTORS-LIST:START - Do not remove or modify this section -->
<!-- prettier-ignore-start -->
<!-- markdownlint-disable -->
<table>
  <tbody>
    <tr>
      <td align="center" valign="top" width="14.28%"><a href="https://github.com/luuuis"><img src="https://avatars.githubusercontent.com/u/161006?v=4&size=100" width="100px" height="100px" alt="Luis Miranda"/><br /><sub><b>Luis Miranda</b></sub></a><br /><a href="#code-luuuis" title="Code">💻</a></td>
      <td align="center" valign="top" width="14.28%"><a href="https://github.com/tabascoz"><img src="https://avatars.githubusercontent.com/u/10350083?v=4&size=100" width="100px" height="100px" alt="Fernando Cunha"/><br /><sub><b>Fernando Cunha</b></sub></a><br /><a href="https://github.com/luuuis/hass_omie/commits?author=tabascoz" title="Code">💻</a></td>
    </tr>
  </tbody>
</table>

<!-- markdownlint-restore -->
<!-- prettier-ignore-end -->

<!-- ALL-CONTRIBUTORS-LIST:END -->
<!-- ha-marketplace:exclude-end -->
