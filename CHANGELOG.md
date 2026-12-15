# Changelog

All notable changes to this project will be documented in this file. See [standard-version](https://github.com/conventional-changelog/standard-version) for commit guidelines.

## [2.1.3](https://github.com/luuuis/hass_omie/compare/v2.1.2...v2.1.3) (2026-12-15)


### Bug Fixes

* **deps:** update dependency pyomie to v1.2.4 ([#154](https://github.com/luuuis/hass_omie/issues/154)) ([88fd210](https://github.com/luuuis/hass_omie/commit/88fd210dc986c9cda6bcc15b013f45c1be1d6467))
* retry setup when omie.es is down at startup ([#147](https://github.com/luuuis/hass_omie/issues/147)) ([7e37564](https://github.com/luuuis/hass_omie/commit/7e375649c19fbfc5bf3a2ee61b43e87ed59ef312))
* vendor pyomie to decouple from version required in Home Assistant ([#155](https://github.com/luuuis/hass_omie/issues/155)) ([66660d8](https://github.com/luuuis/hass_omie/commit/66660d801c942b4f4af37bca3c934d04d9587058))


### Documentation

* replace HACS with the Marketplace and add CONTRIBUTING.md ([#157](https://github.com/luuuis/hass_omie/issues/157)) ([208c149](https://github.com/luuuis/hass_omie/commit/208c149c3202e2b307f995677b92f7745de289b3))

## [2.1.2](https://github.com/luuuis/hass_omie/compare/v2.1.1...v2.1.2) (2026-12-13)


### Bug Fixes

* update pyomie to 1.2.2 ([#133](https://github.com/luuuis/hass_omie/issues/133)) ([680e892](https://github.com/luuuis/hass_omie/commit/680e892786c9c36531eeb07e28aa445a2034c54c))

## [2.1.1](https://github.com/luuuis/hass_omie/compare/v2.1.0...v2.1.1) (2026-11-12)


### Bug Fixes

* today/tomorrow hours incorrect on DST days ([#127](https://github.com/luuuis/hass_omie/issues/127)) ([aae9e89](https://github.com/luuuis/hass_omie/commit/aae9e89ea1c6476f26819e1ec9d10b6138950bbf))


### Documentation

* add luuuis as a contributor for code ([#131](https://github.com/luuuis/hass_omie/issues/131)) ([094b623](https://github.com/luuuis/hass_omie/commit/094b623be5403701e65b99f8d9f1ee86e49e56e7))
* add tabascoz as a contributor for code ([#130](https://github.com/luuuis/hass_omie/issues/130)) ([da77b41](https://github.com/luuuis/hass_omie/commit/da77b412580b1fa49a51fbb7acbff00a38d212f7))

## [2.1.0](https://github.com/luuuis/hass_omie/compare/v2.1.0-beta...v2.1.0) (2026-05-24)


### Features

* expose 15-minute pricing data ([#103](https://github.com/luuuis/hass_omie/issues/103)) ([2b68b38](https://github.com/luuuis/hass_omie/commit/2b68b38a12cc8e144fc541554dba49ebf06e6c9d))


### Bug Fixes

* blocking pytz.timezone call from within event loop ([#118](https://github.com/luuuis/hass_omie/issues/118)) ([88da5eb](https://github.com/luuuis/hass_omie/commit/88da5eb6981f93073ab0ec6e079a5ce9d396382d))


### Build System

* remove prerelease=true ([#120](https://github.com/luuuis/hass_omie/issues/120)) ([d7d5a90](https://github.com/luuuis/hass_omie/commit/d7d5a902d7bcfec5ee8f1735cc5682f486afe2a0))

## [2.1.0-beta](https://github.com/luuuis/hass_omie/compare/v2.0.2...v2.1.0-beta) (2025-11-11)


### Features

* expose 15-minute pricing data ([#103](https://github.com/luuuis/hass_omie/issues/103)) ([2b68b38](https://github.com/luuuis/hass_omie/commit/2b68b38a12cc8e144fc541554dba49ebf06e6c9d))

## [2.0.2](https://github.com/luuuis/hass_omie/compare/v2.0.1...v2.0.2) (2025-10-02)


### Bug Fixes

* reintroduce sensor.spot_price_es ([#100](https://github.com/luuuis/hass_omie/issues/100)) ([87fd1df](https://github.com/luuuis/hass_omie/commit/87fd1df1104438d18df49910f4cbf2c67b8afaf9))

## [2.0.1](https://github.com/luuuis/hass_omie/compare/v2.0.0...v2.0.1) (2025-10-01)


### Bug Fixes

* off by one in _localize_hourly_data ([#98](https://github.com/luuuis/hass_omie/issues/98)) ([16c5988](https://github.com/luuuis/hass_omie/commit/16c5988cc117719611d91811cc354af0448c6f71))

## [2.0.0](https://github.com/luuuis/hass_omie/compare/v2.0.0-beta.3...v2.0.0) (2025-10-01)


### Bug Fixes

* handle OMIE quarter-hourly pricing ([#96](https://github.com/luuuis/hass_omie/issues/96)) ([09bbded](https://github.com/luuuis/hass_omie/commit/09bbdedcdcae3625c77fbd9086001c579ac88abb))


### Miscellaneous Chores

* release 2.0.0 ([75cfbc5](https://github.com/luuuis/hass_omie/commit/75cfbc563185e9fc89d7248c0f75e47289c58eff))

## [2.0.0-beta.3](https://github.com/luuuis/hass_omie/compare/v2.0.0-beta.2...v2.0.0-beta.3) (2025-06-22)


### Bug Fixes

* release notes badge ([#91](https://github.com/luuuis/hass_omie/issues/91)) ([cfc3c13](https://github.com/luuuis/hass_omie/commit/cfc3c131ff67a9e0212e89d9bb3db0bc08939ddb))

## [2.0.0-beta.2](https://github.com/luuuis/hass_omie/compare/v2.0.0-beta.1...v2.0.0-beta.2) (2025-06-22)


### Features

* add shields.io badge to release notes ([8940d02](https://github.com/luuuis/hass_omie/commit/8940d023e9afb2da70072ce1a410527b566356ee))

## [2.0.0-beta.1](https://github.com/luuuis/hass_omie/compare/v1.0.11-beta.1...v2.0.0-beta.1) (2025-06-22)


### ⚠ BREAKING CHANGES

* remove MIBEL adjustment sensors ([#83](https://github.com/luuuis/hass_omie/issues/83))

### Features

* use pyomie to fetch data ([#85](https://github.com/luuuis/hass_omie/issues/85)) ([85ca80d](https://github.com/luuuis/hass_omie/commit/85ca80d238e9198e22122b59ea1779bbe10d28d3))


### Bug Fixes

* remove MIBEL adjustment sensors ([#83](https://github.com/luuuis/hass_omie/issues/83)) ([a6afbb7](https://github.com/luuuis/hass_omie/commit/a6afbb7417d965e4cb54f2196f2f9c14c84c6d39))

## [1.0.11-beta.1](https://github.com/luuuis/hass_omie/compare/v1.0.10...v1.0.11-beta.1) (2025-06-21)


### Build System

* add .release-please-manifest.json ([#76](https://github.com/luuuis/hass_omie/issues/76)) ([c97d68b](https://github.com/luuuis/hass_omie/commit/c97d68bb986d16417bc3995635c89cd853cfd43a))
* remove reference to release-please manifest ([#78](https://github.com/luuuis/hass_omie/issues/78)) ([8e35e31](https://github.com/luuuis/hass_omie/commit/8e35e31b12a47a27fd46268c0e4aed2b1bbd9872))
* remove reference to release-please manifest ([#80](https://github.com/luuuis/hass_omie/issues/80)) ([3835c79](https://github.com/luuuis/hass_omie/commit/3835c79938227f73835aba0c2913dac2a7ee59c5))
* use single package release-please config ([#77](https://github.com/luuuis/hass_omie/issues/77)) ([cd2649a](https://github.com/luuuis/hass_omie/commit/cd2649ae8f8b89f257553de08ff8425c7c39ccb5))

### [1.0.10](https://github.com/luuuis/hass_omie/compare/v1.0.9...v1.0.10) (2024-04-17)


### Bug Fixes

* revert temporarily disable SSL verification due to changes in OMIE.es" ([#64](https://github.com/luuuis/hass_omie/issues/64)) ([688c0ea](https://github.com/luuuis/hass_omie/commit/688c0ea2ea722f9c76c719a6d999820b99d47557))

### [1.0.9](https://github.com/luuuis/hass_omie/compare/v1.0.8...v1.0.9) (2024-04-17)


### Bug Fixes

* temporarily disable SSL verification due to changes in OMIE.es ([#63](https://github.com/luuuis/hass_omie/issues/63)) ([0245c78](https://github.com/luuuis/hass_omie/commit/0245c78245fba0f7177c5cfa2096c2559fa6dee7))

### [1.0.8](https://github.com/luuuis/hass_omie/compare/v1.0.7...v1.0.8) (2024-04-02)


### Bug Fixes

* introduce OMIEDailyCoordinator.__job ([#59](https://github.com/luuuis/hass_omie/issues/59)) ([a89b9ae](https://github.com/luuuis/hass_omie/commit/a89b9ae3b3afa09bcb0b904e87d2f5ef9d1b6f14))

### [1.0.7](https://github.com/luuuis/hass_omie/compare/v1.0.6...v1.0.7) (2024-04-02)


### Bug Fixes

* remove usage of removed DataUpdateCoordinator._job ([#58](https://github.com/luuuis/hass_omie/issues/58)) ([1c49168](https://github.com/luuuis/hass_omie/commit/1c49168a5e0eb28eeddebda78dad42a60848fedb))

### [1.0.6](https://github.com/luuuis/hass_omie/compare/v1.0.5...v1.0.6) (2024-03-16)


### Bug Fixes

* AttributeError: 'dict' object has no attribute 'market_date' ([#54](https://github.com/luuuis/hass_omie/issues/54)) ([13003ad](https://github.com/luuuis/hass_omie/commit/13003ad361a1a55b6db957a9c02cc1e7a202c4ab))

### [1.0.5](https://github.com/luuuis/hass_omie/compare/v1.0.4...v1.0.5) (2024-03-12)


### Bug Fixes

* coordinator refresh handling compatibility with HA 2024.3.0 ([#53](https://github.com/luuuis/hass_omie/issues/53)) ([975950d](https://github.com/luuuis/hass_omie/commit/975950dea43926585021264f58396f34765a3b58))
* **coordinator:** don't attempt to read adjustment value on or after 2024-01-01 ([#52](https://github.com/luuuis/hass_omie/issues/52)) ([57bf258](https://github.com/luuuis/hass_omie/commit/57bf258ca01d676981cb6c05812479e31716eea0))

### [1.0.4](https://github.com/luuuis/hass_omie/compare/v1.0.3...v1.0.4) (2024-03-07)


### Bug Fixes

* use async_forward_entry_setups and async_unload_platforms ([#51](https://github.com/luuuis/hass_omie/issues/51)) ([aeaa3cf](https://github.com/luuuis/hass_omie/commit/aeaa3cf5a2d5bfdc7c8156e69ed52a62304e4bce))

### [1.0.3](https://github.com/luuuis/hass_omie/compare/v1.0.2...v1.0.3) (2024-03-07)


### Bug Fixes

* await async_forward_entry_setup and async_forward_entry_unload tasks during setup/unload ([#50](https://github.com/luuuis/hass_omie/issues/50)) ([0a8bad0](https://github.com/luuuis/hass_omie/commit/0a8bad08d8d474c0fe3868a1571e76930545577b))

### [1.0.2](https://github.com/luuuis/hass_omie/compare/v1.0.1...v1.0.2) (2023-09-07)


### Bug Fixes

* **coordinator:** rely on our own _SCHEDULE_MAX_DELAY instead of private DataUpdateCoordinator property ([#35](https://github.com/luuuis/hass_omie/issues/35)) ([13ad28e](https://github.com/luuuis/hass_omie/commit/13ad28ebe68a2c7c68fbecf8872fca5e81baf3b8))

### [1.0.1](https://github.com/luuuis/hass_omie/compare/v1.0.0...v1.0.1) (2023-09-07)


### Bug Fixes

* **coordinator:** convert DataUpdateCoordinator._microsecond to int before usage ([#33](https://github.com/luuuis/hass_omie/issues/33)) ([7a5c119](https://github.com/luuuis/hass_omie/commit/7a5c1191bde66a166b571f7e967bcab85930467d))

## [1.0.0](https://github.com/luuuis/hass_omie/compare/v0.0.6...v1.0.0) (2023-05-06)


### ⚠ BREAKING CHANGES

* removes _tomorrow sensors and renamed all attributes

### Features

* changed what sensors are available, attributes and correctly handle non-CET local time zones. ([#14](https://github.com/luuuis/hass_omie/issues/14)) ([8e45e8b](https://github.com/luuuis/hass_omie/commit/8e45e8b507f3bf63c67ae13a77ac6c5b7f102f32))


### Bug Fixes

* StatisticsError raised when rolling over to a new day ([#15](https://github.com/luuuis/hass_omie/issues/15)) ([85e3528](https://github.com/luuuis/hass_omie/commit/85e3528ac6813921c765250263428e9671c2b409))
* use constants for "€/MWh" ([#16](https://github.com/luuuis/hass_omie/issues/16)) ([b5ac70f](https://github.com/luuuis/hass_omie/commit/b5ac70f3f8b7b988cb3cf584b7ad4b28e0be8d3f))

### [0.0.6](https://github.com/luuuis/hass_omie/compare/v0.0.5...v0.0.6) (2023-03-26)


### Bug Fixes

* clear _tomorrow sensor attributes when state is unknown ([#7](https://github.com/luuuis/hass_omie/issues/7)) ([204c427](https://github.com/luuuis/hass_omie/commit/204c42786bdf3446490a8a94630d1ee10cdfdc72))
* don't error on shorter days when entering DST ([#10](https://github.com/luuuis/hass_omie/issues/10)) ([58d8a69](https://github.com/luuuis/hass_omie/commit/58d8a69dae3a79404f3aefa2f9cfe6b68e0c886f))
* interpolate language into omie.es link ([#9](https://github.com/luuuis/hass_omie/issues/9)) ([a86a057](https://github.com/luuuis/hass_omie/commit/a86a05758f023a64a2d76eb52da94a4d81f36a34))

### [0.0.5](https://github.com/luuuis/hass_omie/compare/v0.0.4...v0.0.5) (2023-03-03)


### Bug Fixes

* spot/adjustment sensors don't update when a new day rolls over ([#6](https://github.com/luuuis/hass_omie/issues/6)) ([3408325](https://github.com/luuuis/hass_omie/commit/34083256a949ed8a7d359dca3b3b2aae141e2894))

### [0.0.4](https://github.com/luuuis/hass_omie/compare/v0.0.3...v0.0.4) (2023-02-26)


### Features

* reduce number of network calls ([#5](https://github.com/luuuis/hass_omie/issues/5)) ([fc4e8e8](https://github.com/luuuis/hass_omie/commit/fc4e8e887c9fd3b4b6507870cff3ac2924d2662d))


### Bug Fixes

* minor improvement to OMIE device info ([#4](https://github.com/luuuis/hass_omie/issues/4)) ([6a53089](https://github.com/luuuis/hass_omie/commit/6a53089de43b8b18dca77454088a92570ac4618b))

### [0.0.3](https://github.com/luuuis/hass_omie/compare/v0.0.2...v0.0.3) (2023-02-21)


### Bug Fixes

* adds _tomorrow price sensors ([#3](https://github.com/luuuis/hass_omie/issues/3)) ([03f9099](https://github.com/luuuis/hass_omie/commit/03f90997d28ca4f9444a9446a47a3c080da29fd3))

### [0.0.2](https://github.com/luuuis/hass_omie/compare/v0.0.1...v0.0.2) (2023-02-20)


### Bug Fixes

* `AttributeError` when getting next day's data ([#2](https://github.com/luuuis/hass_omie/issues/2)) ([70e7999](https://github.com/luuuis/hass_omie/commit/70e7999e6e9d342ba68f78b71953fe03427b52a9))

### 0.0.1 (2023-02-19)


### Features

* adds OMIE sensors for marginal price and adjustment. support for en/es/pt languages. ([67b52f9](https://github.com/luuuis/hass_omie/commit/67b52f9dbc5f2015ac9c143d76f72b923a17b8ca))
