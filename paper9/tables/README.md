# The table of the appendix

- `A5_figures_with_source.csv`: table A.5 of the paper. One row per number of the Spanish text (the text that was checked; the English one says the same numbers): its section, the sentence (in Spanish), the number as the text gives it, the value of the source, the source (file and line), the verdict and a note.
  - **The verdict:** «coincide» (the source, rounded as the text gives it, is the number of the text), «aproximación» (said in words, with the exact ratio in the note) or «sin fuente» (four rows: what the text says of the conditions of Amayuelas and others, 2026, a citation of another work).
  - **The source:** each file with its line, as paths relative to this folder (`paper9/`); those of paper eight, to `../paper8/`.
  - **The column `cuenta`:** when the value comes from a count (a sum, a difference, a ratio, a product, rows counted), the count, with the file and line of each number.
  - **The column `comprobacion`:** what was checked, row by row, by program: that each file exists in this folder or in `../paper8/`, and that the value is on the cited line, or that the count, made with the numbers read from their lines, gives the value of the row. All 502 rows with a source check out.
- The table was made by program from the final version of the text, as the appendix says.
