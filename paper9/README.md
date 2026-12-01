# Paper nine: G-EMV: Emotion and Reason in an Agent. Knowing Is Not Enough: A Curious Creature in Its Valley

Ninth work in a line of research that began with the engine; it follows directly from the previous one ([`../paper8`](../paper8)). This one gives the creature of paper eight an urge to know, and asks what it does with it.

**Status:** preprint, version 1, December 2026. DOI [10.5281/zenodo.24715455](https://doi.org/10.5281/zenodo.24715455). The English version is the one deposited on Zenodo; the Spanish version is in this folder.

## Author

- Manel Enrico, Independent Researcher, Barcelona. ORCID [0009-0008-1732-6310](https://orcid.org/0009-0008-1732-6310)

## What is here

- `GEMV_paper9_EN.pdf`: the English version of the paper.
- `GEMV_paper9_ES.pdf`: the Spanish version, laid out like the English one.
- `paper9_EN.md`, `paper9_ES.md`: the markdown sources of the two versions (with the image paths pointing to `fig/`; see «Declared changes»).
- `fig/`: the final figures, in English (`_en`) and in Spanish (`_es`), PNG (and PDF for the five made in this work). Figure 2.1 is figure 2.1 of paper eight (`../paper8/fig/fig1_valle_*.png`), copied.
- `code/cantera/paper9/`: the code of this work, at its repository paths. `code/CHECKSUMS_code.md` gives the md5 of every file, in its source and in this copy (see «Declared changes»).
  - **The piece** (the urge to know): `pieza_v2.py`, with the two readings of the urge in `curiosidad_cruce.py` (and their percentiles, `salida/percentiles_C4.json`, which the piece reads when it plays) and the measure of new ground in `pieza_v1.py`.
  - **The four creatures of the sealed experiment:** the earlier one and the one that adds are those of paper eight (`../paper8/code/cantera/paper8/cuerpo_vr1.py`); the curious one and the curious one that adds are `cuerpo_c7.py` (`RG69VP`).
  - **The creatures of the three trials of section 7:** `cuerpo_c11.py` (a joy on finding, and learning from trips), `cuerpo_c13.py` (going out for what it lacks; a weight for coming back empty-handed) and `cuerpo_c15.py` (that weight pointed to where something is left to see).
  - **The launchers:** of the sealed experiment (`lanza_C16.py`, and `puerta_C16.py`, the check that the sealed creatures play as in the trial), of the trial of 200 games (`lanza_C7.py`), of the three trials of section 7 (`lanza_C11.py`, `lanza_C13.py`, `lanza_C15.py`), and of the test of the size and of the two earlier forms, which replayed ten games of paper eight with the pieces in the shadow (`lanza_C2.py`, `lanza_C4.py`, `lanza_C5.py`, `lanza_C6.py`).
  - **The counts** the numbers of the paper come from (`cuentas_C*.py`, `percentiles_C4.py`, `motivo_C20.py`, `peso_viejo_C24.py`, `medida_18_C16.py`, `comprueba_C13.py`, `comprueba_C15.py`), and **the figures** (`figuras_C19.py`, `figuras_C23.py` with the file of labels in both languages `rotulos_figuras_paper9.csv`, `fig3_1_pieza.py` and `fig3_1_pieza_en.py`, and `rehace_figuras.py`).
- `seals/`: the sealed file of the 18 bets as it was sealed, `seals/C16/predicciones_selladas_C16.md`, and `seals/SEALS.md` with its tag, commit, date and md5, and when the first game started.
- `reports/`: the internal reports the paper and its table of numbers rest on (see below).
- `tables/A5_figures_with_source.csv`: table A.5 of the paper: every number of the text with the file and line it comes from, and the count when it comes from one (see `tables/README.md`). The sentences are in Spanish, the language of the text that was checked.
- `data/paper9/`: the summarised data, at paths relative to `cantera/paper9/`: the outputs of the counts (`salida/`), the numbers each figure draws (`figuras/*.csv`) and, for the four data figures, what each of the 800 sealed games contributes to them (`figuras/por_partida.json`).
- `games/`: the manifest of the complete games (`games/GAMES.md` and `games/games_manifest.csv`): folder, game, file, size and md5 of every file of every sealed game.

This folder is meant to sit next to the one of paper eight (`../paper8`), as it does in the repository: the code of this work imports the valley, the creature and the engine from there.

## Names in the code and in the paper

The code, the folders of the games and the reports use working names. The players of the paper are:

| in the paper | in the code and the reports | class and switches |
|---|---|---|
| the earlier one | `RG69rvoz` (A) | `../paper8/…/cuerpo_vr1.RG69V`, `VARS["RG69rvoz"]` |
| the curious one | `RG69rvozP` (B) | `cuerpo_c7.RG69VP`, the switches of A + `pieza_v2` |
| the one that adds | `S69voz` (C) | `../paper8/…/cuerpo_vr1.RG69V`, `VARS["S69voz"]` |
| the curious one that adds | `S69vozP` (D) | `cuerpo_c7.RG69VP`, the switches of C + `pieza_v2` + `pieza_suma` |
| a joy on finding, and learning from trips (section 7) | `RG69rvozE1`, `RG69rvozE2` (E1, E2); with the one that adds, `S69vozF` (F) | `cuerpo_c11.RG69VP3` |
| going out for what it lacks; a weight for coming back empty-handed | `RG69rvozH1`, `RG69rvozH2` (H1, H2); with the one that adds, `S69vozK` (K) | `cuerpo_c13.RG69VP4` |
| that weight pointed to where something is left to see | `RG69rvozH3` (H3) | `cuerpo_c15.RG69VP5` |
| the size and the two earlier forms (appendix A.3) | the pieces in the shadow: `V1`, `V2`, `V3` (first form), `V1r`… (second form), `W1`, `W1p`, `W2` (this piece, its weight alone, with the one that adds) | `lanza_C4.py`, `lanza_C5.py`, `lanza_C6.py` |

The steps of this work are numbered C1, C2… in the names of files and reports; the sealed experiment is C16 (`nueve-sellado-C16`). A «taller» is a trial, and a «puerta» is the check that the code plays exactly as before. In some reports and in the sealed file, the one that adds is called «la gemela» (the twin), its working name in paper eight and at the start of this work.

## The reports

`reports/` holds, unchanged and in Spanish, 16 reports: the 12 the table of numbers cites (`informe_C4`, `C5`, `C6`, `C7`, `C11`, `C12`, `C13`, `C14`, `C15`, `C16`, `C19` and `C24`), and those of C2, C3, C17 and C20, which hold the counts behind the size, the readings of the urge, the limits and the motive. These are working reports: they use working names and the step numbers of this work, and they may cite working files that are not published.

## What is not here

The complete games, because of their size: the 800 games of the sealed experiment (16,200 files, 6.17 GB). They are available from the author on request; their md5, one by one, is in `games/`. Nor are the games of the trials and of the test of the size; their counts are in `data/paper9/salida/`.

Three large outputs of working counts that the paper does not cite are not here either: `cuentas_C1.json` (15 MB), `cuentas_C2.json` and `cuentas_C3_criatura_dia.json`.

## Requirements

Python 3.12 with `numpy==2.4.0`, `matplotlib==3.10.8`, `gymnasium==1.2.3` and `pettingzoo==1.27.0`, as for paper eight.

## How to play a game

From `code/cantera/paper9/`, with `../paper8` next to this folder:

```
python3 -c "import lanza_C16 as X; print(X.una(('RG69rvozP', 'normal+sabores', 30211, 2, '/tmp/valle_test')))"
```

The tuple is (player, world, seed, days, folder): `RG69rvoz`, `RG69rvozP`, `S69voz` or `S69vozP`; `abundancia`, `normal`, `sequia`, `sequia_dura` or `bestias_crian`, followed by `+sabores`. The game is written to `folder/<player>_<world>_s<seed>_d<days>/`. The games of the paper last 40 days, with seeds 30211 to 30250.

This was checked from a copy of this folder next to a copy of `../paper8`: the curious one, normal world, seed 30211, 2 days, comes out file by file equal to the same game played in the working repository (the 20 files of the game compared; `fin.json` differs only in the seconds it took).

## How to remake a figure from the summarised data

From `code/cantera/paper9/`:

```
python3 rehace_figuras.py en <folder>
python3 fig3_1_pieza_en.py <folder>
```

`rehace_figuras.py` draws figures 4.1, 5.1, 6.1 and 8.1 with the program that made them (`figuras_C23.py`, unchanged), reading only `data/paper9/figuras/por_partida.json`; each one is byte for byte the PNG in `fig/`. `es` gives the Spanish ones and also writes the `.csv` of the numbers each one draws, equal to those of `data/paper9/figuras/`. Figure 3.1 is a diagram and reads no data (`fig3_1_pieza.py` for the Spanish one). Figure 2.1 is the one of paper eight.

## Declared changes

Some copies differ from the originals by a declared change, and nothing else:

- `code/`: 14 files, one line each, the line that finds the code of paper eight. In the working repository paper eight is a sibling folder (`os.path.join(os.path.dirname(AQUI), "paper8")`); here it is `../../../../paper8/code/cantera/paper8` from `code/cantera/paper9/` (and, in `cuentas_C2.py` and `cuentas_C3.py`, the root `RAIZ`, `../../../../paper8/code`). The files and lines are in `code/CHECKSUMS_code.md`.
- `paper9_ES.md`, `paper9_EN.md`: the six image paths point to `fig/` (`![](fig/fig2_1_valle_es.png)` instead of `![](fig2_1_valle_es.png)`); nothing else changes.
  - `paper9_ES.md`: md5 of the source `21a59f50f9274b3478b54370d4ce71d7`, of the copy `bd6c85669063f6e2eef86fbd10c1dbdd` (lines 55, 161, 185, 245, 273 and 393).
  - `paper9_EN.md`: md5 of the source `97becca09ceb5fec0c6fc1e0066d8e26`, of the copy `6995b596b5bd68b6ba9cf203db73bef8` (lines 55, 161, 191, 245, 273 and 393).
- `data/paper9/salida/`: 3 files, a path in the author's home folder replaced by `[ruta local]`; the number of lines does not change.
  - `puerta_C11.json`, lines 9 and 19 (md5 of the source `cc26c8ed5422e9df3e08f3a6d6ccff5f`, of the copy `f5a91bb02ecb06ed7772cd1743c8d879`).
  - `puerta_C13.json`, line 9 (md5 of the source `a58346aafc4a6394dae776c8d5eddc10`, of the copy `916646ed6bf2d193f7d26beb1365067e`).
  - `puerta_C15.json`, line 8 (md5 of the source `8d6f9d682948d9ffc62b8499c920390f`, of the copy `248ca508393c7e0b9e2c2805738e15a0`).
- Everything else (the PDFs, `fig/`, `reports/`, `seals/`, the rest of `data/`, `tables/`, `games/`): none.

## Abstract

This work gives an artificial creature that lives in the present an urge to know, and asks what the creature does with it. The creature feels what it loses and what it gains in three dimensions, the body, resources and its bonds with the others; it imagines a short while ahead and decides no further than that. There is no reward and no training, and it has no reasoning part. It lives with seven others in a small valley where they can die.

The curiosity we give it is the simplest kind: an urge to see the ground it has not seen. It is not a fourth need. It is a small piece inside what the creature already feels, with two poles: not knowing weighs on it, and going to see gives it hope.

With it the creature learns its valley. It goes out to look five times as often, on day 10 it knows twice as many bushes in the wild zone, it ends up seeing 85 percent of the valley, up from 74, and more creatures reach the sweet-fruit tree. It has a cost: it takes almost twice the damage in the wild zone, spends more nights away, and its village is well a little less of the time, mostly in the first days. We do not see it live longer or shorter.

We put the same piece in a creature that combines what it feels by adding it up, not with our engine. It moves that creature much less: by day 10 it has made it see just over a third as much new valley as ours. We see no cost to it. This is not for lack of urge. The way of combining what is felt matters a great deal when there is something to discover.

We tried four ways of making that curiosity richer: a joy on finding, going out for what it actually lacks, a weight for coming back empty-handed, and pointing that weight to where something is left to see. In this valley none of them made our creature know more, find more or live longer.

And it uses very little of what it learns. Fruit rots on bushes that someone in the village has seen, almost all the fruit of the tree is lost, and when wounded the creature almost never picks up the medicine it knows where to find. For a body that lives in the present, knowing is not enough: what is missing is going in time, bringing back, storing and telling. That is the question that remains for a reasoning part.

The main results were measured with 18 bets written before playing, over 800 games in new valleys. Seventeen held. The rest was seen afterwards, and we say so each time.

## How to cite

Enrico, M. (2026). G-EMV: Emotion and Reason in an Agent. Knowing Is Not Enough: A Curious Creature in Its Valley. Zenodo. https://doi.org/10.5281/zenodo.24715455

## The series

1. Enrico, M. (2026). G-EMV: A Geometric Architecture of Homeostatic Orientation for Agents. https://doi.org/10.5281/zenodo.21026795
2. Enrico, M. (2026). G-EMV: the Hive. Instinct Suffices: a Whole Life Without Reward. https://doi.org/10.5281/zenodo.21994358
3. Enrico, M. (2026). G-EMV: the Pack. Care Without Reward in a World That Pays for Killing. https://doi.org/10.5281/zenodo.22713650
4. Enrico, M. (2026). G-EMV: Emotion and Reason in an Agent. When Thinking Is Needed. https://doi.org/10.5281/zenodo.22844274 ([`../paper4`](../paper4))
5. Enrico, M. (2026). G-EMV: Emotion and Reason in an Agent. Curiosity, Trust and Commitment. https://doi.org/10.5281/zenodo.23035785 ([`../paper5`](../paper5))
6. Enrico, M., and Sklar, A. (2026). G-EMV: Emotion and Reason in an Agent. Helping Without Commanding. https://doi.org/10.5281/zenodo.23168539 ([`../paper6`](../paper6))
7. Enrico, M., and Sklar, A. (2026). G-EMV: Emotion and Reason in an Agent. Learning by Living: A Creature, Its Sister and a Reason That Lies. https://doi.org/10.5281/zenodo.23674082 ([`../paper7`](../paper7))
8. Enrico, M. (2026). G-EMV: Emotion and Reason in an Agent. A Body That Lives in the Present: A Creature, Its Sister and a Valley. https://doi.org/10.5281/zenodo.24579960 ([`../paper8`](../paper8))
9. Enrico, M. (2026). G-EMV: Emotion and Reason in an Agent. Knowing Is Not Enough: A Curious Creature in Its Valley. https://doi.org/10.5281/zenodo.24715455 (this work)

## License

Code: MIT License (see LICENSE at the repository root). Paper: CC BY 4.0, as deposited on Zenodo.

## Contact

Manel Enrico — manelenrico@gmail.com — ORCID [0009-0008-1732-6310](https://orcid.org/0009-0008-1732-6310)
