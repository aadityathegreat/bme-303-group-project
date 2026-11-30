# Rubric checklist

Source: "Group Project: Cellular Automata Model — Problem statement, requirements, deliverables, and grading rubric" (BME 303, Fall 2026), [Canvas file 94551900](https://utexas.instructure.com/courses/1456213/files/94551900), last updated on Canvas November 3, 2026. The PDF sits at `docs/BME303_Group_Project_Fall2026.pdf` in local clones only. It is gitignored because this repository is public.

Checked November 30, 2026 against commit `976470b`. `cheatgrass.py` was rerun from a clean output folder and reproduced `results/state_counts.csv` byte for byte.

## Key dates

- **Tue Dec 1, 8:00 a.m.** Groups 1–7 present. Every member must attend.
- **Thu Dec 3, 8:00 a.m.** Groups 8–14 present. **Group 11 presents.** Group 10 asks us the first question, and we ask Group 12 the first question.
- **Fri Dec 4, 5:00 p.m.** Upload the code and slides to Canvas. Missing or late files cost 50%.
- Submit a peer-evaluation sheet by the end of each presentation day.
- An unexcused absence on either day zeroes that student's project grade.
- Talk time is 6 minutes plus about 2 minutes of questions. Grace runs to 7:00. After that, each minute started costs 1 point, and the talk is stopped at 8:00.

## Minimum requirements (R1–R9)

| Req | Requirement | Status | Where |
| --- | --- | --- | --- |
| R1 | Problem, motivation, question, and at least one identifiable reference | Met | README question + Pearson, Ortega & Lekberg (2024), *NeoBiota* 96 |
| R2 | 2D grid at least 30×30, at least 4 states including empty, with each state explained | Met | 40×40. States 0 bare, 1 native, 2 cheatgrass, 3 litter |
| R3 | Neighborhood and boundary handling stated | Met | Moore (8 neighbors). Off-grid positions ignored, no wraparound |
| R4 | Transition rules, probabilities, and what happens when a rule can't apply | Met | README rule table and `advance()`. Recruits land only on bare cells, so a blocked recruitment leaves the cell as it is. Say this out loud in the talk |
| R5 | Update order, simultaneous or sequential, consistent, with conflicts resolved | Met | Simultaneous update into a separate next grid. A 50/50 draw breaks native-vs-cheatgrass ties |
| R6 | At least 100 steps, meaning of one step, counts recorded over time | Met | 120 steps. One step is an abstract growing-season cycle. Counts are in `results/state_counts.csv` |
| R7 | Two scenarios with a clearly identified change and the fixed conditions stated | Met | Cheatgrass p = 0.45 vs 0.20. Everything else fixed, with 20 paired seeds |
| R8 | Matplotlib 2D snapshots at labeled times and population-over-time plots for both scenarios, with labels and a legend or color key | Met | `results/grid_snapshots.png` (steps 0, 4, 20, 120, both rows) and `results/state_counts.png` |
| R9 | Comparison, why the results changed, main conclusion, and at least one limitation | Met in README | "What happened" and the limitation paragraph. **These have to go on the slides too** |

## Deliverables (D1–D3)

| Item | Status | To do |
| --- | --- | --- |
| D1 Python code plus run instructions | Met | Run steps are in the README. Parameters and `SCENARIOS` are at the top of `cheatgrass.py`. Upload `cheatgrass.py`, `requirements.txt` and the README |
| D2 Slides (PDF or PowerPoint) | **Missing from repo** | The slides must name all six members and cover motivation, model design, implementation approach, results for both scenarios, comparison and conclusion. Add the final file here or link it |
| D3 Canvas upload of code and slides by Dec 4, 5:00 p.m. | **Not done** | Check that every file opens and that the code runs from the uploaded files alone |

## Instructor grading (75% of the score) and what still affects it

| Criterion | Pts | Notes |
| --- | --- | --- |
| Problem and motivation | 10 | Covered. Put the question and the citation on one early slide |
| Model design and rules | 20 | Covered. Show the state table, the Moore neighborhood, the edges, the probabilities and the simultaneous update with the tie rule |
| Algorithm and correctness | 25 | The code runs and is reproducible. "Reasonable testing" isn't documented anywhere. Mention small-grid checks or the fact that the counts sum to 1,600 |
| Figures and results | 15 | Both figures are labeled, have a color key and cover both scenarios. Walk the audience through each figure |
| Scenario comparison and interpretation | 15 | Covered in the README. The slides need the "why" and a limitation |
| Presentation and questions | 10 | Rehearse to about 6 minutes. Every member should be able to explain the model and the code |
| Code organization and reproducibility | 5 | Covered. Functions, comments, a requirements file and a `--output-dir` flag |

Peer evaluation (25%): five 1–5 scores covering model design, understanding of the code, presentation, answers to questions, and results.

## Sources and integrity

The rubric asks groups to identify every source of material used, including articles, websites, datasets, **code and ideas**. The BME 303 syllabus restricts generative AI. In-class carve-outs covered labs and quizzes, but nobody has confirmed a rule for the group project. If any tool or outside code helped, list it on a sources slide and confirm with Dr. Lima or the TAs before submitting.

## Open items

1. Build the slides (D2) and add them to the repo.
2. Upload the code and slides to Canvas by Dec 4, 5:00 p.m. (D3).
3. Add a sources slide, including the AI or tool disclosure question above.
4. Confirm preferred names for all six members.
5. Rehearse a timed run. Group 11 presents Thu Dec 3.
6. Attend Dec 1 and Dec 3 and turn in a peer-evaluation sheet each day.
