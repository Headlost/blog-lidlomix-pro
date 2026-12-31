[Polski](pl.md) · **English** · [Deutsch](de.md) · [Français](fr.md) · [Italiano](it.md) · [Español](es.md)

# How Lidlomix Pro works

**[Lidlomix Pro website](https://lidlomixpro.zakai.eu/en/)** · [Project origins](https://headlost.github.io/blog-lidlomix-pro/en/poczatki.html) · [Release archive](https://headlost.github.io/blog-lidlomix-pro/en/aktualizacje.html)

Lidlomix Pro is an independent app for selected Monsieur Cuisine Connect kitchen robots. I wanted to follow a recipe from my family notebook just as easily as one built into the appliance. That meant bringing both the instructions and the programme settings onto the screen.

## What happens when you switch on the Connect

The Connect runs Android. A separate home screen lets you launch the original Monsieur Cuisine app or Pro. Both are installed on the same appliance. I wrote the Pro interface and recipe engine in **Rust**. The engine tracks your progress and decides whether to display an instruction, the scale or a programme next.

Older Connect models have limited memory. I keep the catalogue in a local **SQLite** database so that a search for a cake only loads the results needed for the screen. Saved recipes are available offline.

[Getting Pro running on the Connect B2](https://headlost.github.io/blog-lidlomix-pro/en/technika.html)

## From a notebook to the recipe catalogue

You can ask ChatGPT to read a photograph of the page. That sends the photo to the service. Check the ingredients and quantities, then save the recipe as a **JSON** file. Each step can carry its own time, temperature, speed and direction, giving Pro the settings to display when you open a programme.

The Android phone app checks the file and sends it to the paired robot over local Wi-Fi. The first QR code on the Connect is for downloading the app and the second is for pairing. The recipe arrives as a draft for review. Receiving a file does not start the machine.

## How the app uses the scale

The second step in a recipe for Advent cake squares calls for **200 g of almonds**. The target comes from the recipe and appears straight away. The Connect module reads the actual weight from the appliance. Taring the scale resets the reading to 0 g while the target stays at 200 g.

[![An early test on the Connect, shown in Polish. The scale reads 0 g and the recipe calls for 200 g of almonds.](../docs/media/connect-aktualne/wazenie.webp)](https://headlost.github.io/blog-lidlomix-pro/en/waga-i-przepisy.html#wazenie)

Once you confirm the weight, the engine moves to the next step. When it’s time to mix, Pro displays the settings and waits for Start. The Connect module also supplies the temperature and lid status. I use a real appliance to check how the hardware responds to a programme command.

## Installation and updates

The Windows USB installer checks compatibility and installs the package. Pro and the installer share a release number. The Connect module, phone app and recipe databases have separate versions. Updating Pro over Wi-Fi leaves the Connect module unchanged.

[Check compatibility](https://lidlomixpro.zakai.eu/en/#instalacja) · [USB guide](https://headlost.github.io/blog-lidlomix-pro/en/instalacja.html) · [Tester area](https://lidlomixpro.zakai.eu/en/#alfa)

## How I check that it works

On a computer I can check, for instance, whether pressing a button twice skips an instruction. On a Connect I can also compare what the screen shows with the actual scale and motor. The records below separate those checks. See the current compatibility information for your own model.

**Monsieur Cuisine Connect · 31 December 2026**

<details>
<summary>Computer tests and examples</summary>

**31 December 2026 · Pro 0.33.3 · Windows.** All 31 recipe engine tests and five selected application tests passed. The table shows examples. Both ends of the transfer ran on the same computer. No physical phone or appliance took part.

| Case | Observed result |
| --- | --- |
| Paste one valid JSON block, then two at once | The importer accepted the single recipe and rejected the ambiguous input. |
| Omit a required programme setting | The engine rejected the incomplete step. |
| Send the same recipe twice | Only one pending draft remained. Once it left the list, the app accepted the recipe again. |
| Try invalid pairing details, then pair correctly and send a recipe | The first attempt failed. The second produced a draft with its photo, ingredients and steps. |
| Confirm the same instruction twice | The first confirmation advanced from step 1 to 2. The second left the recipe at step 2. |
| Stop at a programme boundary | Advancing the simulated clock by 30 seconds after Stop did not start the next programme. |

The test starts with a **500 g target**. The simulated scale reads 0 g after taring, then 500 g after the load changes. Five seconds later, the weighing step is still open. Pausing and resuming preserves the reading. Confirming the weight moves the recipe to the next programme, where it waits for Start. The simulated motor speed is still zero.

</details>

<details>
<summary>Device observations and test status</summary>

- **[B2 and C3 · Pro 0.24.0, Connect 0.23](https://headlost.github.io/blog-lidlomix-pro/en/lidlomix-pro-0-24-0.html).** On B2, Pro received controller data. In an early C3 trial the timer counted down while the blade stood still. In a later trial a person at the machine confirmed five seconds of mixing followed by a stop.
- **[C3 scale polling](https://headlost.github.io/blog-lidlomix-pro/en/lidlomix-pro-0-24-0.html).** We measured 60 intervals between weight requests before the change and 60 after it. The mean dropped from 641 to 120 ms. Several requests can return the same reading. The measurement tells us how often Pro asks for data. It cannot establish sensor latency or scale accuracy.
- **[USB and Pro 0.33.3, Connect 0.51](https://lidlomixpro.zakai.eu/en/#instalacja).** Hardware results for this combination are pending as of the date above. Earlier observations apply to the individual B2 and C3 devices tested. The Connect package does not support Smart.

</details>

## Reporting an observation

On the [forum](https://headlost.github.io/blog-lidlomix-pro/en/spolecznosc.html), give the model, MC, Pro and Connect versions, action, expected result and actual result. Separate what the screen showed from what you observed on the appliance. Omit serial numbers, account details, network names and QR codes. Send diagnostic reports through Diagnostics in the tester area. Keep them out of public GitHub issues.

---

The app and installer source code is private. This description of behaviour does not define a public API.

[← Lidlomix Pro](../README.md) · [Lidlomix Pro website](https://lidlomixpro.zakai.eu/en/)
