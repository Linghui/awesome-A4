# What does a finer pixel grid keep?

Background fact only: [University of Canterbury Computer Science Education Research Group / CS Unplugged, Image Representation](https://www.csunplugged.org/en/topics/image-representation/), images displayed using pixels and how changing representation changes what we see. The two grid designs, rule, player prompts, and worksheet text are original CC0 1.0. No source exercises, diagrams, or wording reused.

The two grids have the same 64 × 64 viewBox-unit display area. Fine grid is 8 × 8; coarse grid is 4 × 4. An aligned group of four fine cells maps to one coarse cell: 3 or 4 dark yields dark; 0, 1, or 2 dark yields light (including a tie). Fine-row strings, with 1=dark: 00000000, 00000010, 00110000, 00110001, 00111101, 00111001, 00000001, 00000000. Exact 4 × 4 block counts: [0,0,0,1], [0,4,0,1], [0,4,3,2], [0,0,0,1]. Coarse rows: 0000, 0100, 0110, 0000. C3 is 3→dark and D3 is 2→light. The broad bend stays visible; the isolated top mark and thin line at the right disappear. The chosen rule is a toy teaching model, not a claim about actual devices or universal resampling.

Digital and mathematical verification only, no printed-board or user trial.
