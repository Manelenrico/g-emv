# The sealed experiment

The file of bets is the version stored in the git tag of the seal (`git show nueve-sellado-C16:cantera/paper9/predicciones_selladas_C16.md`), that is, as it was sealed, before any game of seeds 30211 to 30250 was played. The tag `nueve-sellado-C16` and its commit are in the author's private working repository, not in this public one; the tag was pushed there, on GitHub, before the first game started. The tag, its commit and the date GitHub records for the push can be shown to anyone who asks the author. «same today» says whether the working file is still identical.

| name | tag | commit | commit date | tag date | file | md5 | same today |
|---|---|---|---|---|---|---|---|
| C16 | `nueve-sellado-C16` (annotated) | `78d980f5` | 2026-11-27 20:57:29 +0100 | 2026-11-27 22:48:24 +0100 | `C16/predicciones_selladas_C16.md` | `0e1a4ae915651a23a0d9424d1402a007` | yes |

## The bets were stored before the first game

| bets stored (commit) | tag made | tag on GitHub | first game started (folder on disk) |
|---|---|---|---|
| `78d980f5` 2026-11-27 20:57:29 +0100 | 2026-11-27 22:48:24 +0100 | 2026-11-27 21:48:28 UTC (22:48:28 +0100), as GitHub records the push | `valle_experimento_C16/RG69rvoz_abundancia+sabores_s30211_d40`, 2026-11-27 22:49:02 +0100, 34 s after the push |

The last game ended on 2026-11-28 at 22:17:35 +0100. The date of the appendix of the paper («27 November 2026») is that of the tag and the push.

## The frozen code

The sealed file gives the md5 of the code that plays the four creatures and counts the bets: 17 pairs of file and md5, of 15 different files, because its table of the four creatures lists `cantera/paper8/cuerpo_vr1.py` twice (for the earlier one and for the one that adds) and `cantera/paper9/cuerpo_c7.py` twice (for the curious one and for the curious one that adds), each time with the same md5. All are equal today in the working repository. In this folder, five of the files of paper nine it lists (`code/cantera/paper9/cuerpo_c7.py`, `curiosidad_cruce.py`, `lanza_C7.py`, `pieza_v1.py` and `pieza_v2.py`) differ from the sealed ones in one line each, the line that finds the code of paper eight; their md5 in the source, equal to the sealed one, and in the copy are in `../code/CHECKSUMS_code.md`. The other three of paper nine (`cuentas_C16.py`, `lanza_C16.py`, `medida_18_C16.py`) are unchanged. The files of paper eight and the engine it lists are in `../../paper8/code/`, equal to the sealed ones.
