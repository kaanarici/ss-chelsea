# Reconstructing the last 125 minutes

[Investigation](README.md) · [Primary records and source notes](evidence/records.md)

The question is narrow: **which of two wrecks requires less unexplained movement after *Chelsea* passed her last reported light?** The calculation cannot tell us whether either wreck is hers. I selected the case after seeing the plate report. This was a retrospective search, not a blind prediction.

## 1. Place the lights

![The inquiry’s account of passing Hasbro’ Light at 8:20, slowing after ten and hearing the whistle at 10:25.](figures/course.png)

*Board of Trade, [page 1, right column](https://plimsoll.southampton.gov.uk/SOTON_Documents/Plimsoll/18363.pdf#page=1).*

I interpret “Hasbro’ Light” as North Haisborough lightship. The [1889 North Sea Pilot](https://archive.org/details/1889-north-sea-pilot) gives two ways to put it on a chart. Its bearings are magnetic. All distances below are nautical miles, one mile equal to 1,852 metres.

- **From Dudgeon.** Printed pages 196–197 put Dudgeon lightship at 53°14′36″ N, 0°57′15″ E, and Haisborough 28 miles away on SE ½ S. That is 140.625° magnetic. I used a regional approximation of 16.75° west from the pilot’s chapter headings, giving 123.875° true.
- **From Cromer.** Pages 195 and 207 give a roughly eastward magnetic run of 10½ miles from Cromer lighthouse. I used [Trinity House’s published position](https://www.trinityhouse.co.uk/notice-to-mariners/2/2025-cromer-lighthouse) and the same variation. The two estimated starts are 0.43 miles apart. They come from the same pilot, not independent surveys.

The pilot predates the loss by 14 years. I could not verify the exact moorings on 10 May 1903. The exercise assumes the same stations, treats historical coordinates as WGS84 and ignores the swing of the lightships. Neither start tests an entirely different interpretation of “Hasbro’.”

## 2. Follow the reported headings

The court calls the first course magnetic. I assume the same convention for the second. Subtract 15.9° from each heading for west variation in 1903. This is a different correction from the one for the 1889 pilot.

| Local ship time | Magnetic course | True course | Speed | Distance |
| --- | --- | ---: | ---: | ---: |
| 20:20–22:04 | NNW, 337.5° | 321.6° | 9 knots | 15.6 nm |
| 22:04–22:25 | NW by N ½ N, 331.875° | 315.975° | 2 knots | 0.7 nm |

I took the middle of the reported slowdown window, treated the estimates as speeds through water and used the first whistle as the endpoint. The collision followed seconds later. The model uses two WGS84 geodesic legs, with no course change for the final helm order. It does not model deceleration, compass deviation, leeway, the sinking itself or movement of wreckage. A speed over ground would change how the residual should be interpreted.

For the magnetic correction, [IGRF](https://www.ncei.noaa.gov/products/international-geomagnetic-reference-field) evaluated at a representative point off Norfolk gives −15.896°. To check it independently of the voyage script:

```sh
uv run --with ppigrf==2.2.0 python - <<'PY'
from datetime import datetime
from math import atan2, degrees
import ppigrf
east, north, up = ppigrf.igrf(1.3, 53.1, 0, datetime(1903, 5, 10))
print(degrees(atan2(east.item(), north.item())))
PY
```

## 3. Account for the missing distance

The master gave a passing distance of about ¾ mile, not a bearing. I allowed the full ¾ mile in whichever direction helps each site most, separately. This yields an approximate lower bound under the model, not an estimate of the actual tide.

```text
gap = distance from the no-current endpoint to the wreck
minimum mean drift in knots = max(0, gap − 0.75) / (125 / 60)
```

| Check | 9293 | 9504 |
| --- | ---: | ---: |
| From Dudgeon, true bearing | 99.9° | 101.8° |
| Direction needed from the predicted endpoint | 284.9° | 286.1° |
| Minimum average drift, primary start | 3.65 kn | 1.37 kn |
| Minimum average drift, Cromer-derived start | 3.68 kn | 1.41 kn |
| Range of minima across 54 cases | 3.17–4.14 kn | 0.90–1.88 kn |
| Minimum if the ship could choose any heading at all | 3.12 kn | 1.11 kn |

The last line ignores both headings: subtract the full 16.3 miles and 0.75 mile from the straight-line start-to-wreck distance, then divide by the elapsed hours. It checks whether the conclusion depends entirely on compass arithmetic.

The grid combines two starting points, three speeds (8.5, 9, 9.5 knots), three slowdown times (22:03, 22:04, 22:05), and three west variations (15°, 15.9°, 17°). It holds the second speed and final time fixed. The 54 combinations share assumptions and are not 54 independent observations. They give no probability of identity.

![Kirkcaldy’s account at 9:30 p.m.: the tide set north and east at 2½ knots.](figures/tide.png)

*Board of Trade, [page 2](https://plimsoll.southampton.gov.uk/SOTON_Documents/Plimsoll/18363.pdf#page=2).*

The central reconstruction requires at least 1.30 knots westward for 9504 and 3.51 for 9293, allowing the entire passing offset to the west. Extending the other crew’s observation over the whole trip would make both fits worse. The pilot describes a north-northwest ebb near Haisborough (p. 207), but the stream varies with time and place. Neither is a tide record along *Chelsea*’s track.

## 4. Look beyond the two wrecks

I kept all 55 UKHO entries within 12 nautical miles of the pilot’s Dudgeon position on true bearings 90°–180°. This sector is a search choice, not a confidence region. I then allowed 3 knots of drift for 125 minutes plus the passing distance: a 7-mile radius about the endpoint. Three knots is the pilot’s spring rate at Haisborough, not a speed limit for the entire area.

That leaves 25 entries. Ten lack a sonar length. Six have recorded lengths of 55–85 m: 9259, 9270, 9272, 9291, 9504 and 9508. The last two have blank name fields. The length window is a rough ±15 m check around *Chelsea*’s registered length. It would miss a broken ship like 9293 as measured in 2021. I retained 9293 in the direct comparison regardless. A different selection could change this list.

## Reproduce the work

Run from the repository root with Python and [uv](https://docs.astral.sh/uv/). The first command needs only the two included CSVs and pyproj. No account or external data service is required to repeat the calculations.

```sh
uv run --with pyproj==3.8.0 python voyage.py
MPLBACKEND=Agg uv run --with pyproj==3.8.0 --with matplotlib==3.11.2 python figures.py
```

[contacts.csv](evidence/contacts.csv) stores UKHO identifiers, name presence, endpoint gaps, sonar dimensions and, for the two compared sites only, range and bearing from Dudgeon. Gaps are computed before rounding. Distances are rounded to four decimal places and bearings to three for replay, not to imply historical accuracy. To check the regional selection or change the reference track, rebuild from the [UKHO ZIP](https://datahub.admiralty.co.uk/portal/sharing/rest/content/items/60c0908526b844a68494c038a457e1a7/data) rather than reusing the saved gaps.

```sh
uv run --with pyproj==3.8.0 --with beautifulsoup4==4.15.0 python extract.py /path/to/wreck.zip
```

This overwrites `evidence/contacts.csv`, prints the archive hash and extracts the phone note. Compare the hash with [the source notes](evidence/records.md) before interpreting changes. To rebuild `evidence/ships.csv` as well, pass a second argument: a local directory containing `Palmer2.html`, `Palmer2WQ.html` and their linked 1883–85 ship pages saved with the original subdirectories. The source links are in [the CSV](evidence/ships.csv). The parser reads table text, not text inside newspaper images.

To regenerate the six facsimiles, use Poppler and ImageMagick with the inquiry and casualty PDFs linked in the source notes. The script prints the temporary folder holding full-page renders for comparison.

```sh
sh crops.sh /path/to/18363.pdf /path/to/1903.pdf
```
