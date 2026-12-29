# 🕰️ Kindle Dashboard · turn the screen your Kindle sleeps on into a quiet board

[中文](README.md) · [English](README.en.md)

**Time · Chinese lunar calendar and solar terms · weather · the book you are reading · countdowns · to-dos — put the book down and they are all there.**

> A sleeping Kindle usually shows one book cover, or a plain "Sleep". Replace it, and that 300 ppi e-ink panel stops sitting idle.

![Version](https://img.shields.io/github/v/release/winrich/dashboard.koplugin?label=version&color=blue)
![KOReader plugin](https://img.shields.io/badge/KOReader-plugin-blueviolet.svg)
![Jailbroken Kindle](https://img.shields.io/badge/Kindle-jailbroken-lightgrey.svg)
![No dependencies](https://img.shields.io/badge/dependencies-none-brightgreen.svg)
![中文 / English](https://img.shields.io/badge/languages-zh%20%7C%20en-orange.svg)

[![GitHub stars](https://img.shields.io/github/stars/winrich/dashboard.koplugin?style=social)](https://github.com/winrich/dashboard.koplugin)
[![Last commit](https://img.shields.io/github/last-commit/winrich/dashboard.koplugin)](https://github.com/winrich/dashboard.koplugin/commits/master)
![Repo size](https://img.shields.io/github/repo-size/winrich/dashboard.koplugin)

| 🧩 16 widgets | 🌍 81 cities · 43 zones | ⏱️ 5 minutes | ⚡ 0.45 s |
|---|---|---|---|
| three boxes, mix freely | 34 in China · 47 overseas | default clock step | one full-screen pass, no inversion |

> ⭐ **If this keeps a little less dust off your Kindle, please give it a star.**

---

## 🤔 What your Kindle does while it sleeps

The book goes down, the screen dims, and then it just lies there — most of the time that panel is idle.

- 😴 Want tomorrow's weather before bed? Wake it, leave the reader, find the app, come back
- 😴 The built-in screensaver cycles through the same covers; after a while it may as well be blank
- 😴 Want a clock and a temperature on the desk? That means buying another e-ink clock — another panel, another cable
- 😴 The few dates you keep in mind (whose birthday, how long until the holiday) have nowhere to live
- 😴 Leave it on all night and you worry about the battery

**This plugin takes over the sleeping screen**: put the book down and the board appears; touch it and you are back on the page. No second app, no changes to the Kindle system — delete the folder and it is gone.

---

## 🆚 How it compares

| Approach | What you get | What it costs |
|---|---|---|
| Built-in Kindle screensaver | One cover, or the word "Sleep" | A panel that sits idle most of the time |
| A weather app on your phone | Weather and calendar | Unlock the phone, get past the lock screen and notifications |
| A separate e-ink desk clock | Time and temperature | Another panel, another cable, another purchase |
| **This plugin** | Time, lunar calendar, weather, the book you are reading, countdowns, to-dos — on the Kindle you already own | Install once, then it is there whenever you put the book down |

One thing the alternatives cannot offer: **it is the reader itself**. The book, the page you reached, the cover — it already knows all of it, so you never type anything in.

---

## 🧠 The 30-second version

```mermaid
flowchart LR
  A["Reading"] -->|put it down · press power · let it sleep| B["The board appears"]
  B -->|one touch| C["Back on the same page"]
  C --> A
```

```text
board = time + lunar calendar + weather + current book + countdowns + to-dos
```

All of it lives in **three boxes** (top, middle, bottom), one item per box. Portrait and landscape each keep
their own arrangement, switchable under Appearance in the menu.

---

## 🖼️ What it looks like

![Portrait dashboard](preview/en/portrait-1.png)

![Landscape dashboard](preview/en/landscape-1.png)

*Rendered at exact device pixel size — these are not photos. The real panel is 300 ppi e-ink, closer to print. Shown in the default Card grey theme; Newsprint is covered in the next section.*

The same machine can be arranged in many ways:

![Four layouts](preview/en/overview.png)

*Left to right, top to bottom: clock and lunar · clock and month · air and sun/moon · countdown and to-do*

---

## 🎨 Refresh and theme

An e-ink refresh costs the same **no matter how large the area is**. The panel sweeps the whole glass from the previous frame to the next; updating four rows takes the same number of passes as updating all of it. Measured on the device: one commit takes a fixed **0.45 s** — the same order as turning a page in KOReader.

So this version drops the "wave sweeping across the screen" idea: that needs one commit per stripe, and N stripes cost N × 0.45 s — four hundred of them would take over three minutes. There is now exactly one: **the whole screen at once, with no inversion**. The screen never flashes black and back; it simply presses down once.

What is left of the flicker comes from mid-greys. A grey has to stop at an exact potential, so the waveform modulates across several frames and overshoots; with a large grey field repainting together, it reads as the whole area dimming. Hence two palettes:

| Theme | Surface | During a refresh |
|---|---|---|
| **Card grey** (default) | 0xEE paper with white cards; depth comes from card vs paper | A light overall dim, already subtle |
| **Newsprint** | Pure white with black rules and black type, two levels only | Large white areas barely move, only black ink changes — the calmest |

Switch under Appearance → UI theme; it applies and repaints at once. If any flicker bothers you, use Newsprint — the cost is a harder, less soft look.

The reverse does not work: **never black background with white type**. Black↔white is the largest jump of all.

---

## 🧩 Three boxes, fifteen things

Portrait and landscape are both three boxes (top / middle / bottom), each taking one item from a list:

| Useful ones | What they show |
|---|---|
| Clock and weather | Big clock, with temperature, condition and feels-like on the right |
| Big clock | Time only, at maximum size |
| Lunar and solar term | Month 10 Day 4 · Year of the Horse · day 6 of Start of Winter · 10 days to Minor Snow |
| Now reading | Cover, title, author, progress — it remembers where you stopped |
| Countdown | The pinned date as a big "18 days to go", plus three more below |
| To-do | Today's list; finished items get a tick and turn grey |
| Weather set | Big weather, today + 3 days, 7-day forecast, air quality detail, sun and moon |
| Status set | Humidity / wind / AQI row, battery and WiFi, month calendar |
| Side column | Landscape right-hand column, stacked: lunar date, solar-term progress, sun and air |

Fifteen in total (grouped above) — fill the boxes however you like. Portrait and landscape keep separate
arrangements, and one tap restores the defaults.

Anything that *can* be a shape **is** a shape: humidity is a droplet, wind is a wind line, air quality is a dial,
WiFi is three arcs (plus a slash when not connected), to-do progress is a row of blocks, and each pollutant
carries a bar showing how far it is from the national limit. One glance is enough — no need to read every word.

81 built-in cities (34 in China: municipalities, provincial capitals, Hong Kong / Macao / Taiwan; 47 overseas)
and 43 time zones, plus any city you add yourself (see "Outside China"). Chinese and English, switchable
in the menu.

---

## 🚀 Installing on a Kindle

Requires a jailbroken Kindle with KOReader already installed (those two steps are outside this project).

**Install with the App Store (recommended)**: install [appstore.koplugin](https://github.com/omer-faruq/appstore.koplugin) first,
then open Tools → App Store → Plugins, search `dashboard`, tap Install and restart. Later updates are available
from "Check plugin updates" — no manual file copying.

Tested on **Kindle Paperwhite 3 (KPW3, 1072×1448, 300 ppi) with KOReader v2026.07.1**. Other models have not been verified one by one; the layout scales with screen size (`S = min(width, height) / 600`), so size differences are absorbed by that formula as long as KOReader runs. On older KOReader builds `crash.log` may show errors such as `registerTouchZones` — upgrade KOReader first.

1. Connect the Kindle by USB and open its storage.
2. Copy the whole `dashboard.koplugin` folder into `koreader/plugins/`
   (the folder name must end in `.koplugin`, otherwise it is skipped).
3. Eject safely, then **fully quit and reopen** KOReader — replaced files are not reloaded while it is running.
4. Menu → Settings → Screen → Screensaver → Dashboard → "Open dashboard".
   City and time zone are guessed from the device time zone first; change them under
   "Location & weather → City" if wrong.

No git? Click **Code → Download ZIP** on the repo page and copy the `dashboard.koplugin` folder into `koreader/plugins/`. Once versions are published they will also appear under [Releases](https://github.com/winrich/dashboard.koplugin/releases) as a ready-made `dashboard.koplugin.zip`.

---

## 👆 Using it

| Gesture | What happens |
|---|---|
| Tap | Refresh weather and air quality |
| Tap the countdown / to-do card | Opens the list (re-pin, tick off, go add); tapping elsewhere still refreshes |
| Swipe up | Leave the board, back to reading |
| Swipe down from the top edge | The board's own menu (appearance, location & weather, content, display & power, language, help) |
| Swipe left or right | Portrait ↔ landscape (Kindle has no accelerometer, so this is manual) |

A small hint line stays at the bottom. A tap wakes the screen while it is asleep, and refreshes while it is awake.

The board is full-screen and covers KOReader's own menu, so the swipe-down menu is the board's; when the board is closed you can find the same settings at Settings → Screen → Screensaver → Dashboard.

### What the menu looks like

Six groups on top, and every page fits one screen in both orientations — no paging:

| Group | What is inside |
|---|---|
| Appearance | Portrait · Landscape (rotate right) · Landscape (rotate left) · UI theme▸ · Portrait layout▸ · Landscape layout▸ · Copy portrait layout to landscape · Restore default layout |
| Location & weather | City▸ (81 built-in + **any custom city you add**) · Detect my location (by IP) · Device time zone▸ · Weather service▸ · Refresh weather now |
| Content | Countdown▸ · To-dos▸ |
| Display & power | Show dashboard while asleep (screensaver) · Footer gesture hints · Relayout · Power saving▸ |
| Language | Follow KOReader · 中文 · English |
| Help | Gesture and path cheat sheet, with the current version in its title |

▸ means there is another level. Switching orientation is on the first page of Appearance; the theme is
Appearance → UI theme; what goes in a given box is under Appearance → Portrait layout / Landscape layout →
box A/B/C → widget.

In portrait, boxes A and B have the same height and width and share the same 12 available widgets — any
widget can go in either box. Box C and the landscape boxes keep their own shorter lists based on width.

---

## 📅 Adding a date or a to-do

Menu → "Content" → "Countdown / To-dos" → Add, in **two steps**:

1. Type the name (e.g. `Mom's birthday`);
2. Then pick the date: year, month and day are three columns you scroll, defaulting to today.
   No keyboard for the date part.

Kindle has no usable Chinese IME, so dates are always picked and names should be short. If the name happens to contain a date (`Christmas 2026-12-25`), it is split out and used as the default for step 2.

The first countdown you add is pinned automatically; only one can be pinned. Finished to-dos are cleared after 30 days.

---

## 🌍 Outside China

34 cities in China (municipalities, provincial capitals, Hong Kong / Macao / Taiwan) and 47 overseas —
**plus custom cities: any place not on the list can be added yourself.** The picker has three top-level
groups: "Cities in China", "Overseas cities" and "Custom cities". China then has three sub-groups, and
overseas splits into Asia, Europe, North America, South America, Oceania and Africa. The interface
itself is bilingual.

Menu path and coordinate fallback are in the first item below. A city changes the weather source only,
never the clock.

- **Add a city that is not listed**: menu → "Location & weather → City → Custom cities → Add a city".
  Type a name and the board looks up its coordinates online; if several places share the name, pick from
  the candidates. If nothing matches, or you want to set the coordinates yourself, enter them as
  `Name,latitude,longitude` (for example `Suzhou,31.30,120.60`, English commas). Typing Chinese on a
  Kindle means switching to pinyin, so an English name or pinyin is easier. The new city is selected
  immediately; long-press it to delete. Custom cities change only where the weather comes from, never
  the clock.
- **The city only changes the weather, never the clock.** Picking "New York" moves where the weather comes from; the clock keeps following the time zone you are in. Watching New York weather from Beijing is normal, and dragging the clock along with it would be the bug.
- **Don't want to hunt through the list**: menu → "Location & weather" → "Detect my location (by IP)". It looks up the approximate location of your network once and picks the nearest city. If it fails it shows why and leaves your settings untouched.
- **Daylight saving is handled.** London, Paris, New York, Los Angeles, Sydney, Auckland and others shift by an hour under their local rules; Mexico and Brazil have abolished DST and use a fixed offset; Egypt and Morocco have irregular rules and are also fixed.
- **Overseas cities use Open-Meteo for weather.** QWeather's air-quality endpoint only covers stations in China, so overseas coordinates get no AQI; those cities go straight to Open-Meteo (no key required) and the footer still names the source.
- The header shows a plain offset such as `UTC+8` / `UTC-5`, and during DST it shows the offset actually in effect.
- **"Device time zone" is the board's only time-zone setting**: the clock, lunar date, moon phase and sunrise/sunset are all shown in it. Most Kindles never set a system time zone (`/etc/localtime` points at a file that does not exist), so this entry only appears under "Location & weather" when the device reports no system time zone. It defaults to Beijing time; getting it wrong shifts every time on the board. "Detect my location" sets it for you.

On first run, before you have picked a city, the board follows the device time zone if the device reports one (a UTC+9 device gets Tokyo) and otherwise uses Beijing with UTC+8, so there is nothing to configure before it works.

When upgrading from v3.1 or earlier, a time zone you had picked under the old "Time zone" entry is carried over to "Device time zone" automatically — there is nothing to set up again.

---

## 🌤️ Weather: works without any API key

By default it uses Open-Meteo, which needs no account: temperature, condition, humidity, wind, sunrise and sunset are all fine. Only air quality is estimated from PM2.5/PM10 concentrations (the footer says "fallback").

For the official Chinese AQI and more local detail, get a key from QWeather (<https://console.qweather.com>), then on the device: menu → "Location & weather" → "Weather service" → fill API Host and API Key → "Test connection". **No USB or file editing needed**; settings live in KOReader, so a key can be changed at any time.

The free tier allows 50,000 calls a month; this plugin uses about 48 refreshes a day across three endpoints — roughly 4,300 a month.

---

## 🔋 Why it feels "always on"

Because it is the screensaver. Put the book down, let it sleep, or press the power button, and the screen stays on the board instead of jumping back to a cover. Menu → "Display & power" → "Show dashboard while asleep (screensaver)" turns this off.

One thing to know: e-ink stops its CPU while asleep, so the picture is static — **the clock shows the time it fell asleep**. Touch to wake and it corrects itself immediately. Keeping minutes ticking means staying awake on USB power, which is not recommended: a lithium battery held at full charge for months can swell.

### Power

When it stays on, the power goes mostly into how often the screen refreshes. Defaults: the clock updates every **5 minutes**, weather every **1 hour**, and ghosting is cleared every **180 minutes** — roughly 288 screen updates a day.

Clearing ghosts no longer inverts the screen: it pushes a mild full-screen waveform that is barely visible, and only every 8th time performs a real full refresh.

All of it is adjustable under Menu → "Display & power" → "Power saving". Push the clock to 10 or 30 minutes and the number of screen updates drops proportionally; pick "Only on touch" and it stops moving on its own — it corrects itself when you tap, and costs almost nothing; turn ghost clearing off for a quieter screen, at the price of a faint afterimage when one layout stays up for hours.

Below 10% battery it throttles by itself (clock drops to a 30-minute step, weather and full refresh stop) until you plug in. That threshold can be turned off.

---

## ❓ Troubleshooting

| Symptom | Check first |
|---|---|
| No "Dashboard" entry in the menu | Folder name ends in `.koplugin`, and it sits in `koreader/plugins/` |
| Black or blank screen | `koreader/crash.log` — usually a missing icon path |
| Text but no weather icons | Did `icons/` get copied with the folder? |
| Temperature stuck at `--°` | Menu → "Location & weather" → "Weather service" → "Test connection"; `401` usually means Host and Key do not match |
| Footer says "Open-Meteo (fallback)" | No key configured (normal), or the QWeather path failed |
| Still shows cover / Sleep after sleeping | Make sure "Show dashboard while asleep" is ticked |
| Sluggish for a few seconds after waking | It is fetching weather synchronously; this version adds a 25-second grace period |
| Clock stuck at the sleep time | Waking rebuilds the layout; if it never moves, check `crash.log` |
| Cannot swipe up to exit | Confirm you are on a current version; a `registerTouchZones` error in the log means KOReader is too old |
| Layout unchanged after rotating | Pick it manually in menu → "Appearance" |
| Refresh flicker still bothers you | Menu → "Appearance → UI theme" → "Newsprint" |

More, including exact log strings: [DEVELOPMENT.md](DEVELOPMENT.md) (Chinese).

---

## ⚠️ Known limits

- Opening the board and rotating each cost one full-screen refresh (~0.5 s), during which the panel dims slightly. That is the physical floor of e-ink, not a stall.
- Minutes only: a seconds hand on e-ink leaves permanent ghosting.
- Long names are truncated with an ellipsis, not wrapped (single-line widget).
- Weather requests are synchronous: offline, a refresh can stall for up to 20 seconds.
- With the screensaver hook active, KOReader's native slide-to-unlock no longer appears — wake by touching the screen or pressing the power button.
- Cover images are cached in `settings/dashboard_covers/` (latest 6 only); old ones are not deleted immediately when you switch books.
- IP lookup is city-level and may land on a neighbouring city; fix it once by hand and it will not be changed again.
- A small line of stock Kindle time (12-hour, with `AM`/`PM`) may occasionally show up in the top-left corner. It is the stock status bar, which only writes into the framebuffer and normally never reaches the panel (verified against an actual photo: that corner is blank on screen); if it ever does, tap the board to trigger a repaint and it clears.

---

## 🗑️ Uninstalling

Delete the `koreader/plugins/dashboard.koplugin` folder. The plugin writes no startup entries, does not touch the Kindle framework, and modifies no system files.

---

## 📜 Changelog

### v3.4 – v3.10 · Layout

- Removed "Today's actions"; countdown moved to two columns with a centre divider, and the left-column type was reduced by 20%
- Portrait boxes A and B now share the same height (258du each, box C 148du) and the same pool of 12 widgets — any widget fits in either box
- Added compact layouts for the month calendar and 7-day forecast; all Chinese and English previews regenerated

### v3.11 – v3.17 · Custom cities

- Added Open-Meteo geocoding: type a city name to look up its coordinates, with manual latitude/longitude fallback (see "Outside China")
- Custom-city menu, candidate list for duplicate names, and a bilingual "looking up cities" hint
- Fixed two on-device failures: the TouchMenu candidate page crashing back to the bookshelf when it lacked `icon/callback`, and a freeze from the virtual keyboard's flash when tapping "Add a city"
- Stub tests and static checks cover candidates, empty results, lookup failures, out-of-range coordinates and illegal `align` values

### v3.18 · Air-detail display

- An illegal `align="left"` on `HorizontalGroup` makes the whole row invisible (on the device: only the AQI number showed, all six detail cells blank); changed to the valid `"top"`
- Same fix applied to the lunar-label and sexagenary rows, with a static check to prevent regressions

### Since then

- v3.19: listed on App Store, with in-device install and update checks; bilingual install instructions added to both READMEs
- v3.20: `_meta.lua` gained `name` / `version` to fix a false plugin-name clash during App Store install; both READMEs converted to plain Markdown to fix incomplete rendering inside App Store
- v3.21: landscape cards B and C are now equal width (681 px each, with the odd pixel on the right to keep the A-card edge aligned). Both zones share one 11-component whitelist, so any component fits in either card. All 11 components were verified in both cards with 22 simulated and 22 on-device screenshots — no clipping or overflow
- v3.22: the Battery & WiFi component's two footer lines now carry live info — the battery cell shows estimated time left (read from sysfs `time_to_empty`/`time_to_full`, with a full-charge estimate while charging), and the network cell shows the device IP when connected. Missing readings are omitted rather than guessed or placeholderd; both are TTL-cached so refresh cost is unchanged. Verified in portrait C and landscape B/C layouts
- v3.23: some devices (e.g. the KPW3's `max77696-battery`) do not export `time_to_empty_*`, so v3.22's time-left never showed. When sysfs has no reading, the board now falls back to KOReader's own batterystat method (accumulated charge consumed ÷ accumulated seconds for the rate, then current charge ÷ rate), with an "about" prefix to distinguish estimates from measured values. No new sampling or disk writes — it only reads batterystat's existing `battery_stats.lua`; if no stats exist, nothing is guessed. Verified on-device in landscape B: "about 20h 20m left" plus IP, no clipping
- v3.24: the weather cache is now bound to its city (`city` field). On startup or city change, a cache from a different city (including legacy caches without `city`) is treated as expired and forces a fresh fetch; switching cities mid-fetch triggers an immediate follow-up fetch for the new city. When a fetch fails or the device is offline, the footer honestly marks "Previous city / last update" or "Showing last update" instead of silently presenting another city's weather as current

---

## 💝 Supporting this project

If you find this project helpful, you are welcome to voluntarily tip the developer. Tipping is entirely voluntary: it comes with no extra services and no guarantee of priority maintenance. The project stays permanently open source and free.

![WeChat reward QR code](assets/wechat-reward.jpg)

---

⭐ **If this project helps you, please give it a star.** ⭐

*To read or modify the code, check layout metrics and algorithms, or reproduce the verification: see [DEVELOPMENT.md](DEVELOPMENT.md) (Chinese)*
