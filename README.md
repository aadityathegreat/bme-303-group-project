# BME 303 Group 11 project draft

## Cheatgrass and native perennial cover

**Question.** How does lowering cheatgrass establishment change the timing and extent of cheatgrass cover when it competes with native perennial grass for open ground?

Cheatgrass (*Bromus tectorum*) is an invasive annual grass in the western United States. In a field experiment, Pearson, Ortega, and Lekberg found that invasive annual bromes produced abundant litter and slowed perennial establishment. That gives us a reason to track litter separately from open ground. The probabilities here are illustrative model inputs.

**Reference.** Pearson, D. E., Ortega, Y. K., & Lekberg, Y. (2024). Invaders break assembly rules to beat the natives: How cheatgrass cheats. *NeoBiota, 96*, 299–324. [doi:10.3897/neobiota.96.129679](https://doi.org/10.3897/neobiota.96.129679)

## Run the model

From this folder, run `.venv/bin/python cheatgrass.py` if the local environment is already set up. For a fresh copy, use Python 3.12:

```sh
python3.12 -m venv .venv
.venv/bin/python -m pip install -r requirements.txt
.venv/bin/python cheatgrass.py
```

The script runs both scenarios in `SCENARIOS`. Change the two probabilities there to repeat the experiment with different values. The constants above that block control the grid, number of steps, initial composition, and seeds. Use `--output-dir PATH` to write results elsewhere.

- [Grid snapshots](results/grid_snapshots.png) show steps 0, 4, 20, and 120 from the first planned seed pair (303).
- [State-count figure](results/state_counts.png) shows mean counts across all 20 runs in each scenario. Both panels use the same axes.
- [Raw counts](results/state_counts.csv) record every state at every step for each scenario and seed. Counts sum to 1,600 cells per row.

## Model and update rules

Each cell is a patch of ground on a 40 × 40 grid. The starting state of each patch is drawn independently with probabilities 62% bare ground, 20% native perennial grass, 8% living cheatgrass, and 10% litter. A cell looks at its eight surrounding sites, including diagonals, using a Moore neighborhood. At edges and corners the model ignores positions beyond the grid.

| Current state | Next-state rule |
| --- | --- |
| 0, bare ground | Check establishment for both grasses. The chance for either species is `1 - (1 - p)**n`, where `p` is its per-neighbor probability and `n` is the number of neighboring cells of that species. If neither succeeds, the site stays bare. If both succeed, a 50/50 draw decides the occupant. |
| 1, native perennial | Dies and leaves bare ground with probability 0.08. Otherwise it stays occupied. |
| 2, living cheatgrass | Becomes litter after its one-step life cycle. It can contribute to establishment in neighboring bare cells during this update. |
| 3, litter | Clears to bare ground with probability 0.55. Otherwise it remains litter. |

One step is an abstract growing-season cycle. It has no calibrated duration. All cells update simultaneously. The program counts neighbors and checks rules on the current grid, writes results to a separate grid, then records counts. A newly cleared patch can receive recruits on the following update. Once a grass disappears, that species has no local source to bring it back.

**Baseline** uses cheatgrass `p = 0.45`. **Reduced establishment** uses `p = 0.20` as a hypothetical change in recruitment conditions. Both use native `p = 0.07`, the same mortality and litter clearance, and 120 updates. For each of 20 seeds (303–322), the two runs start on the same grid and use the same random draws for each cell and update.

## What happened

Across the 20 paired runs, baseline cheatgrass rose from 8.1% mean cover at step 0 to 14.4% at step 1. The reduced-establishment runs peaked at their initial 8.1% mean cover. Median time until the cheatgrass count first reached zero was 37 steps at baseline and 11 steps with reduced establishment. At step 120 both scenarios averaged 81.2% native cover and had zero living cheatgrass in every run.

The lower establishment probability reduces the chance that cheatgrass claims an open patch before native grass reaches it. Living cheatgrass turns into litter every step, so missed recruitment quickly shrinks the pool of living cheatgrass neighbors. Native cells can carry over between steps and keep contributing recruits as open patches become available. This creates a large early difference and similar endpoints in this model.

The model uses one uniform patch size, fixed probabilities, and local recruitment. Real sites can receive seeds from elsewhere or from a seed bank. Those sources are missing here, so the simulated disappearance times describe the model's behavior.

## Course requirements and remaining work

- **Code.** The Python script, dependency list, run instructions, two scenarios, and three generated results are ready for group review. The model uses NumPy arrays and functions. The main implementation challenges were avoiding edge wraparound and making all transitions use the same old grid.
- **Slides.** PDF or PowerPoint. Include all six group members, the question and reference, model states and rules, how simultaneous updates and ties work, both result figures, why the outcomes differ, and a limitation. Mention the programming challenges and that the code uses functions without custom classes.
- **Presentation.** Group 11 presents Thursday, December 3. Plan for six minutes and about two minutes of questions. Group 11 asks Group 12 the first question. Group 10 asks Group 11 the first question. Everyone attends December 1 and December 3 at 8:00 a.m. CT and turns in a peer-evaluation sheet by the end of each presentation day.
- **Submission.** Upload the runnable Python files with supporting material and the final slides by Friday, December 4 at 5:00 p.m. CT. The Canvas FinalProject category was empty when checked November 22. The project is worth 19% of the course grade. The rubric sets a 50% reduction for late or missing files and an individual zero for an unexcused absence on either presentation day.

Canvas roster: Aaditya Ananth, Aarnav Bansal, Hunter Durbon, Abhiram Redd Nimma, Harnek Sabharwal, and Ranviir Saini. Confirm preferred names and the project topic with the team before finalizing slides.

[Project page](https://utexas.instructure.com/courses/1456213/pages/final-group-project) · [Rubric](https://utexas.instructure.com/courses/1456213/files/94551900) · [Assignments](https://utexas.instructure.com/courses/1456213/assignments) · [Group roster](https://utexas.instructure.com/groups/802986/users)
