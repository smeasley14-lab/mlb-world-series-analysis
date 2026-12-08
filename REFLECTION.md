# Decision Brief & Reflection

## Executive Decision Brief

### Predicting World Series Finalists: Is a More Complex Model Better?

**Business Question and Objective**

The goal of this analysis was to determine whether regular-season MLB performance statistics can help identify teams most likely to reach the World Series. More specifically, I wanted to evaluate whether using multiple performance metrics produces better predictions than relying on winning percentage alone.

To answer this question, I compared two predictive models using MLB team data from the 2020 through 2025 seasons. The dataset included 180 team-season observations across all 30 MLB teams. Both models were trained on data from 2020–2023 and evaluated using the 2024 and 2025 seasons, which were excluded from training.

**Model Comparison and Findings**

Model A served as the baseline and used regular-season winning percentage as its only predictor. Model B included four predictors: winning percentage, OPS (on-base plus slugging), ERA (earned run average), and run differential. The purpose of Model B was to determine whether combining offensive, pitching, and overall team performance would improve predictions.

Each model ranked teams by their estimated probability of reaching the World Series. I evaluated performance by comparing the two highest-ranked teams from each season with the actual World Series finalists.

Across the two test seasons, there were four actual finalists. Model A correctly identified one, resulting in a top-two recall of 25%. Model B correctly identified two, resulting in a top-two recall of 50%.

Model B performed better overall, but the results were not consistent across both seasons. In 2024, Model B correctly identified the Los Angeles Dodgers and New York Yankees, while Model A identified only the Dodgers. However, neither model correctly identified a finalist in 2025.

These findings suggest that including additional performance statistics can improve predictions, but they also demonstrate that regular-season performance does not fully capture what determines postseason success.

**Recommendation and Business Implications**

Based on these results, I recommend using Model B as a supplemental tool for evaluating potential World Series contenders rather than relying exclusively on winning percentage.

Model B's higher recall suggests that a combination of offensive, pitching, and overall performance metrics provides more useful information than a single statistic. This approach could help analysts compare teams, identify strong contenders, and support discussions about postseason expectations.

However, I would not recommend using either model to make automatic predictions or high-stakes decisions. The evaluation covered only two seasons and four actual finalists, making the results too limited to establish reliable future performance. The shortened 2020 season also introduces differences in the historical data.

The best approach would be to continue evaluating Model B over additional seasons, monitor its accuracy, and consider other factors that may influence postseason outcomes.

Ultimately, Model B provides a better starting point for analysis, but its predictions should support human judgment rather than replace it.

## Technical & Design Reflection

For this project, I expanded my original MLB analysis by improving the semantic model, comparing two predictive models, and developing a dashboard that communicates the results to different audiences.

**Semantic Model and AI Documentation**

I added descriptions to the Malloy semantic model to explain important fields, measures, and relationships. These included definitions for winning percentage, OPS, ERA, and run differential, along with guidance about how each variable should be interpreted. I also documented the difference between Model A and Model B and included cautions about the shortened 2020 season and the limitations of interpreting correlations.

The goal was to make the dataset easier for an AI assistant to interpret without requiring the user to understand every underlying field. However, I have not yet completed a documented before-and-after AI query test, so I cannot confirm how much these changes improved its responses.

**Visualization Approaches**

| Approach | Strength | Limitation |
|---|---|---|
| Vega-Lite | Useful for structured statistical charts and comparing variables | Less flexible for highly customized layouts |
| React | Allows greater control over interactive elements, tables, and presentation | Requires more development and testing |
| Plotly | Supports interactive charts with tooltips and detailed comparisons | Can become visually cluttered when displaying many teams |

The dashboard uses these approaches to present historical performance, team comparisons, and predictive results. I organized the information so users could explore the broader baseball data before reviewing the model evaluation and recommendation.

**Design Review and Reflection**

I considered two hypothetical audiences when reviewing the dashboard: a client success manager with limited baseball knowledge and a Dodgers fan who understands baseball statistics. This scenario-based review highlighted two potential improvements: explaining unfamiliar metrics in plain language and clarifying how teams were selected for the model comparison.

The most important lesson from this project was that a more complex model does not automatically produce reliable predictions. Although Model B identified more finalists than Model A, both models struggled in 2025. I also learned that dashboard design requires more than displaying accurate numbers. The information needs to be organized so users can understand the results and make an informed decision.

Overall, this project strengthened my understanding of predictive modeling, semantic documentation, and the importance of communicating analytical results clearly.
