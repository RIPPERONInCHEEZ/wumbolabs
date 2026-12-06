+++
title = "Evaluations"
description = "Compare what was tested, on which GPU, and under which conditions. Every model links back to the original evidence."
template = "labs_index.html"
sort_by = "weight"

[extra]
back_label = "Back to Home"
back_url = "/"
+++

## Historical evaluation notice

The catalog includes results from WELP and other testing methods. Historical results keep their original scores and verdicts; a new version of WELP does not imply a retest.

Compare results only when the methods and test conditions support the comparison.

Each model page lists tested hardware and source links before the results. A model tested on several GPUs can have distinct results for each deployment.

The catalog lists the artifact from the recommended configuration when available. Otherwise, it lists the newest published configuration with a recorded artifact. Select the artifact to see all tested configurations.

Model pages link to the original reports at their exact commits in [WumboLabs/evaluations](https://github.com/WumboLabs/evaluations).
When a public structured export is available, the event also links directly to the pinned JSON.
