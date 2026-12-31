[← Lidlomix Pro](../README.md)　|　[Polski](pl.md) · **English** · [Deutsch](de.md) · [Français](fr.md) · [Italiano](it.md) · [Español](es.md)

# How Lidlomix Pro works

**Monsieur Cuisine Connect · 31 December 2026**

Lidlomix Pro is an independent Android application for selected Connect devices. This page documents observable behaviour and tests run by the project author. The application source is private. The examples describe a test build and do not define a public API.

## Components and responsibilities

| Component | Role | What to check separately |
| --- | --- | --- |
| Connect home screen | Lets you choose the factory Monsieur Cuisine app or Pro. | A working menu tells us the interface loaded. Receiving hardware readings is a separate check. |
| Lidlomix Pro | Written in Rust. It queries a local SQLite database for the results needed on each screen. The recipe engine tracks the current step. | An installed catalogue works offline. Downloading updates requires internet access. |
| Android phone | Reads and checks a JSON recipe, then sends it over local Wi-Fi to the paired Connect. | App download and pairing use different QR codes. The recipe arrives as a draft. |
| Connect module | Connects Pro to the appliance and reports weight, temperature and lid state. | Record the model and versions of the factory app (MC), Pro and the module when comparing results. |
| USB installer and Diagnostics | The Windows installer checks compatibility and installs the package. Diagnostics collects test results, including failed attempts. | A successful write still requires verification after restart. |

[App architecture](https://headlost.github.io/blog-lidlomix-pro/en/technika.html) · [Catalogue and import history](https://headlost.github.io/blog-lidlomix-pro/en/poczatki.html) · [Release history](https://headlost.github.io/blog-lidlomix-pro/en/aktualizacje.html)

**Versioning.** Pro and the USB installer share a release number. The Connect module, phone app and recipe databases have independent versions. Updating Pro on the appliance leaves the Connect module unchanged.

## From a recipe to a cooking step

1. **Prepare.** If you use ChatGPT, you share the photo or text with that service. Review the quantities and save the recipe as JSON. Browsing an installed catalogue does not require ChatGPT.
2. **Transfer.** Send the recipe from the paired phone. Review it under Recipe drafts on the Connect. Receiving a file does not start a programme.
3. **Run.** Instructions wait for confirmation. A weighing step keeps the target and the live reading separate. A programme step carries its own settings, including time, temperature, speed and direction.

### A state transition you can check

The test starts with a **500 g target**. The simulated scale reads 0 g after taring, then 500 g after the load changes. Five seconds later, the weighing step is still open. Pausing and resuming preserves the reading. Confirming the weight moves the recipe to the next programme, where it waits for Start. The simulated motor speed is still zero.

## Local verification

**31 December 2026 · Pro 0.33.3 · Windows.** All 31 recipe engine tests and five selected application tests passed. The table shows examples. Both ends of the transfer ran on the same computer. No physical phone or appliance took part.

| Case | Observed result |
| --- | --- |
| Paste one valid JSON block, then two at once | The importer accepted the single recipe and rejected the ambiguous input. |
| Omit a required programme setting | The engine rejected the incomplete step. |
| Send the same recipe twice | Only one pending draft remained. Once it left the list, the app accepted the recipe again. |
| Try invalid pairing details, then pair correctly and send a recipe | The first attempt failed. The second produced a draft with its photo, ingredients and steps. |
| Confirm the same instruction twice | The first confirmation advanced from step 1 to 2. The second left the recipe at step 2. |
| Stop at a programme boundary | Advancing the simulated clock by 30 seconds after Stop did not start the next programme. |

## Evidence from physical devices

- **[B2 and C3 · Pro 0.24.0, Connect 0.23](https://headlost.github.io/blog-lidlomix-pro/en/lidlomix-pro-0-24-0.html).** On B2, Pro received controller data. In an early C3 trial the timer counted down while the blade stood still. In a later trial a person at the machine confirmed five seconds of mixing followed by a stop.
- **[C3 scale polling](https://headlost.github.io/blog-lidlomix-pro/en/lidlomix-pro-0-24-0.html).** We measured 60 intervals between weight requests before the change and 60 after it. The mean dropped from 641 to 120 ms. Several requests can return the same reading. The measurement tells us how often Pro asks for data. It cannot establish sensor latency or scale accuracy.
- **[USB and Pro 0.33.3, Connect 0.51](https://lidlomixpro.zakai.eu/en/#instalacja).** Hardware results for this combination are pending as of the date above. Earlier observations apply to the individual B2 and C3 devices tested. The Connect package does not support Smart.

## Reporting an observation

On the [forum](https://headlost.github.io/blog-lidlomix-pro/en/spolecznosc.html), give the model, MC, Pro and Connect versions, action, expected result and actual result. Separate what the screen showed from what you observed on the appliance. Omit serial numbers, account details, network names and QR codes. Send diagnostic reports through Diagnostics in the tester area. Keep them out of public GitHub issues.
