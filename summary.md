# JLCEDA PCB summary: PY32F003 Supermini TSSOP20

Read-only parser output. Coordinates and geometry are in JLCEDA native units; no conversion was assumed.

## Counts

- pcb_components: 21
- pads: 131
- nets: 29
- pad_net: 105
- tracks: 169
- vias: 14
- layers: 60
- board_outline: 1
- copper_pours: 2
- design_rules: 18
- rule_selectors: 9

## Outline bounding box

```json
{
  "min_x_native": -400.0,
  "max_x_native": 400.0,
  "min_y_native": 551.1811,
  "max_y_native": 1751.1811,
  "width_native": 800.0,
  "height_native": 1200.0
}
```

## PCB components

| Ref | Value | Footprint | X | Y | Rotation | Layer | Pads |
|---|---|---|---:|---:|---:|---|---:|
| C1 |  | fe83112af6a3ca92 | 125 | 350 | 90 | Bottom Layer | 2 |
| C16 | 100nF | C0603 | -225 | 325 | 90 | Top Layer | 2 |
| C2 |  | fe83112af6a3ca92 | -124.997 | 350.004 | 270 | Bottom Layer | 2 |
| C3 |  | fe83112af6a3ca92 | -225 | -200 | 180 | Top Layer | 2 |
| C4 |  | fe83112af6a3ca92 | -150 | 125 | -90 | Top Layer | 2 |
| C5 |  | fe83112af6a3ca92 | 150 | 125 | -90 | Top Layer | 2 |
| D1 |  | 8e43ce6d37e7fbee | 225 | -325 | 270 | Bottom Layer | 2 |
| D3 | LED-RED | LED0603_RED | 75 | 325 | 90 | Top Layer | 2 |
| D4 | LED-RED | LED0603_RED | 150 | 325 | 90 | Top Layer | 2 |
| H1 |  | HDR-TH_4P-P2.54-V-M | 0 | -550 | 180 | Bottom Layer | 4 |
| H2 |  | 53ecc29674386206 | 350 | -75 | 270 | Bottom Layer | 10 |
| H3 |  | 53ecc29674386206 | -350 | -75 | 270 | Bottom Layer | 10 |
| R1 |  | 89072cbc9918961d | 0 | 325 | 270 | Top Layer | 2 |
| R2 |  | 89072cbc9918961d | 225 | 325 | 270 | Top Layer | 2 |
| R3 |  | 89072cbc9918961d | -150 | 325 | 90 | Top Layer | 2 |
| R4 | 10K | R0603 | -75 | 325 | 270 | Top Layer | 2 |
| SW1 |  | ca8cd9e20a3f81ac | 175 | 475 | 0 | Top Layer | 2 |
| SW2 |  | ca8cd9e20a3f81ac | -175 | 475 | 180 | Top Layer | 2 |
| U1 |  | 8b83bd0fa6ee29d9 | 0 | 350 | 270 | Bottom Layer | 3 |
| U10 |  | TSSOP-20_L6.5-W4.4-P0.65-LS6.5-BL | 0 | -150 | 0 | Top Layer | 20 |
| X1 |  | 208b0c97209d1f92 | 0 | 125 | 180 | Top Layer | 4 |

## Track length by net (native units)

```json
{
  "$1N50": 189.43725981866925,
  "$1N59": 76.57276889633062,
  "$1N60": 76.57276889633062,
  "3.3V": 2222.665777555345,
  "GND": 614.4169482637952,
  "PY_NRST": 935.9186415215222,
  "PY_PA0": 308.9163656269357,
  "PY_PA1": 271.3044625363907,
  "PY_PA12": 355.2145584642163,
  "PY_PA13": 728.6982091399576,
  "PY_PA14": 852.7460750029945,
  "PY_PA2": 250.59129913636167,
  "PY_PA3": 302.0356156142189,
  "PY_PA4": 369.0469718515284,
  "PY_PA5": 479.99231091085574,
  "PY_PA6": 445.81697185152836,
  "PY_PA7": 378.8056156142189,
  "PY_PB5": 558.9345052235689,
  "PY_PB6": 334.5063656269358,
  "PY_PB7": 387.48669757780635,
  "PY_PF0": 327.80531193494375,
  "PY_PF1": 239.67586181268877,
  "PY_PF4": 1098.7653205256363,
  "VIN": 1447.2787296526012
}
```
