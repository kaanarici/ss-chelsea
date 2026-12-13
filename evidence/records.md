# Evidence notes

[Investigation](../README.md) · [Calculations](../METHOD.md)

## What the hydrographic records say

Source: UK Hydrographic Office, [Wrecks and Obstructions, text download](https://datahub.admiralty.co.uk/portal/sharing/rest/content/items/60c0908526b844a68494c038a457e1a7/data). Look up `wreck_id` in `Wrecks.txt`, especially `surveying_details`. This is a rolling download. The table below condenses dated observations from the October 2026 file. Dimensions are survey lengths and widths in metres, not ship specifications.

| ID | Observation | What was recorded |
| --- | --- | --- |
| 9293 | September 1972 | A loss near Dudgeon, with an approximate position. |
| 9293 | June 1989 | A diver reports a small wreck. No identifying object described. |
| 9293 | 18 August 1993 | Broken wreckage, 73 × 43, height 1.3. |
| 9293 | 10 September 2021 | Degraded remains, about 40 × 19, height 2.3. The numeric length field says 40.3. |
| 9504 | 13 October 1992 | Broken wreck, 80 × 20, height 5.4. |
| 9504 | 12 August 1993 | Partially broken, 75 × 16, height 5.0. |
| 9504 | 18 August 1996 | Plate reported. Entry dated 23 August. Transcription below. |
| 9504 | 26 March 2018 | Partially broken, 72.6 × 16.8, height 5.7. Survey HI1515. |
| 9508 | 26 March 2018 | Intact and partly buried, 60.9 × 13.7, height 3.7. |

The transcription in 9504, with whitespace collapsed:

> 23.8.96 DIVED 18.8.96. BRASS PLATE RECOVERED WITH WORDING 'PALMERS SHIPBUILDING & IRON COMPANY LTD, ENGINEERS, JARROW ON TYNE, 1884, NO.459'. (P BURROWS, TELECON).

The entry gives no separate dive position, photograph or chain of custody. It ties the report to the catalogue record, not independently to a particular part of the wreck. The current name field is blank. A blank field does not establish that nobody has identified the wreck privately or elsewhere.

### Why 9293 remains in contention

[East Coast Diving’s information sheet](https://eastcoast-diving.co.uk/wp-content/uploads/2025/07/Wreck-Chelsea.pdf) calls the site *SS Chelsea*. Reading its last three digits as decimal minutes places it about 12 m from 9293. It gives the ship’s dimensions, not an independent measurement of the wreck.

[Wessex Archaeology, wreck sheet 11, feature 72565](https://nsip-documents.planninginspectorate.gov.uk/published-documents/EN010109-000320-6.3.14.1%20Archaeological%20Assessment%20of%20Geophysical%20Data.pdf#page=173) shows the actual side-scan image for **9293**, including a spread of debris measuring 138.5 × 68.3 m. The main cluster measures 56.8 × 33.2 m. The sheet explicitly attributes the possible identity to UKHO. The different survey footprints are a warning against excluding this wreck on length alone. Neither publication reports an identifying find.

For **9504**, the [UKHO seabed catalogue](https://seabed.admiralty.co.uk/) lists the 2018 Outer Dowsing Channel to The Would survey, HI1515, at 1 m resolution (dataset `428129c6-f444-42b5-8d23-0b747e3f9dae`). I checked the metadata, not the underlying depth grid. The diagram in the article is a reconstruction, not sonar.

## Documents from 1903

- [Crew List Index Project, official number 89641](https://www.crewlist.org.uk/data/vesselsnum?officialnumber=89641) links the ship to the [Board of Trade inquiry into *Chelsea* and *Kirkcaldy*](https://plimsoll.southampton.gov.uk/SOTON_Documents/Plimsoll/18363.pdf), issued 31 July 1903. Use the names and date to find it. The printed number reads 6545; OCR can turn the last digit into a 3. [6543 is *Glantivy*](https://plimsoll.southampton.gov.uk/SOTON_Documents/Plimsoll/18364.pdf).
- Page 1: builder, dimensions, passage, collision and lifebuoy. Page 2: rescue and opposing ship’s account. Page 3: court’s findings and names. Page 1 describes sinking in two minutes; the other account describes the fog lifting within ten minutes. Neither supplies a surveyed sinking position.
- [Lloyd’s casualty returns, 1903](https://collections.lrfoundation.org.uk/asset/raw/casualty/1903.pdf#page=19), PDF page 19, collision table, first row. The return corroborates the general area, voyage, date and gross tonnage, not a particular wreck.

## Builder records

[Jarrow](https://www.tynebuiltships.co.uk/Palmer2.html) and [Willington Quay](https://www.tynebuiltships.co.uk/Palmer2WQ.html) are retrospective compilations by Tyne Built Ships. Each [ship row](ships.csv) links to its individual history. `year` is the list year, `yard` the build number, `dudgeon` a literal text match, and `bores_stroke_in` the first parseable pair of cylinder diameters and stroke, in inches. A blank is not evidence of a different engine. The survey of 68 histories is a name search, not 68 proven exclusions.

[*Goldcliffe*](https://www.tynebuiltships.co.uk/G-Ships/goldcliffe1882.html) is outside the date window. She was built at Willington Quay and engined at Jarrow. The yard-number conflict therefore survives even if the place on the plate refers to the engine works. [*Lady St Germans*](https://www.tynebuiltships.co.uk/L-Ships/ladystgermans1884.html) has an incomplete history and [*Boileau*](https://www.tynebuiltships.co.uk/B-Ships/boileau1884.html) went missing on another route. The 1883 [*Gelert*](https://www.tynebuiltships.co.uk/G-Ships/gelert1883.html) was lost off Norfolk, but at Scroby Sands off Great Yarmouth.

[Tyne & Wear Archives, User Guide 5, p. 4](https://northeastmuseums.org.uk/archives/files/13565-shipbuilding-outfitting-registration-and-repair.pdf#page=4) groups references 1211, 1357, 1479 and 1727 under Palmers. These are leads, not four verified engine registers. The books themselves were not consulted.

## Image credits and provenance

The monochrome images are cropped facsimiles from the 1903 Board of Trade report digitised by the University of Southampton’s Plimsoll project and the 1903 return digitised by Lloyd’s Register Foundation. The colour plot is computed from the two UKHO records and the historical sailing directions. No image of a plate or a wreck has been reconstructed.

Contains public sector information, licensed under the [Open Government Licence v3.0](https://www.nationalarchives.gov.uk/doc/open-government-licence/version/3/), from the UK Hydrographic Office. No endorsement implied. [Portal and terms](https://datahub.admiralty.co.uk/portal/apps/sites/#/marine-data-portal).

| Source file | SHA-256 of copy examined |
| --- | --- |
| UKHO ZIP | `9d02a418f08582dbd9eabd0b8821ec8a877649dfeb9c8a93f514491a01fa04cf` |
| Inquiry PDF | `bfb55328a6a0bdea1c2aea6a46df00225ee654b0a133b561f29b638bb56d91a6` |
| Casualty returns PDF | `e2ccd35c9715fe347a24e9d2014755b5a5430c614de4880e32a55c91fd8a8789` |
| [1889 pilot PDF](https://archive.org/download/1889-north-sea-pilot/1889%20North_Sea_Pilot.pdf) | `8390d7795016222cfc7712787afb924c5aad2bb6c2b0e2e7ef05182f8df207c1` |
