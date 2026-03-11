# Final Project Report: Unsupervised Learning on Wine Chemistry Data

## Executive Summary
This project applies unsupervised learning to the UCI Wine dataset to discover natural product segments based on chemical composition. Four model variations were compared: KMeans (k=3), KMeans (k=4), Agglomerative Clustering (Ward, k=3), and DBSCAN (eps=2.2, min_samples=5).

Although DBSCAN achieved the strongest raw internal metrics, it labeled 30.9% of observations as noise, which reduces practical usability for full-portfolio segmentation. KMeans (k=3) was selected as the final model because it provides complete coverage of all wines, clear segment profiles, and competitive clustering quality.

## 1. Main Objective
The primary objective is to identify meaningful wine segments using unsupervised clustering so stakeholders (for example, product strategy and portfolio teams) can:

- understand natural groupings in wine composition,
- support differentiated product positioning,
- improve communication of portfolio diversity.

Approach focus: clustering.

## 2. Dataset Description
- **Dataset**: UCI Wine dataset (via scikit-learn built-in loader)
- **Records**: 178 wines
- **Features**: 13 continuous chemical attributes
- **Examples of attributes**: alcohol, malic_acid, flavanoids, color_intensity, proline
- **Relevance**: Chemical composition is directly linked to style, quality signals, and market positioning.

This dataset is appropriate for clustering because it contains multiple continuous variables that may reveal latent structure without requiring labels.

## 3. Data Exploration and Preparation
### 3.1 Data Quality Review
- Checked shape, data types, and summary statistics.
- No missing values were detected in the 13 features.
- Continuous variables operate on different scales (for example, proline range is much larger than nonflavanoid_phenols), requiring normalization before distance-based clustering.

### 3.2 Preparation Steps
- Applied feature standardization using z-score scaling:
  - $x' = \frac{x-\mu}{\sigma}$
- Retained all original features (no feature removal) because each may contribute to chemical differentiation.
- Added PCA (2 components) as a diagnostic visualization aid.

### 3.3 PCA Snapshot (for interpretability)
- Explained variance ratio:
  - PC1: 0.3620
  - PC2: 0.1921
- Combined variance in first two components:
  - $0.3620 + 0.1921 = 0.5541$ (55.41%)

## 4. Model Variations and Comparison
The project compared four model variations (requirement: at least three).

### 4.1 Compared Models
1. KMeans with k=3
2. KMeans with k=4
3. Agglomerative Clustering (Ward linkage) with k=3
4. DBSCAN with eps=2.2 and min_samples=5

### 4.2 Evaluation Metrics
- Silhouette Score (higher is better)
- Davies-Bouldin Index (lower is better)
- Calinski-Harabasz Score (higher is better)
- Practical coverage of dataset (fraction of records assigned to clusters)

### 4.3 Results Table
| Model | Clusters | Silhouette | Davies-Bouldin | Calinski-Harabasz | Noise Ratio |
|---|---:|---:|---:|---:|---:|
| KMeans (k=3) | 3 | 0.2849 | 1.3892 | 70.9400 | 0.0000 |
| KMeans (k=4) | 4 | 0.2586 | 1.8170 | 56.1888 | 0.0000 |
| Agglomerative (ward, k=3) | 3 | 0.2774 | 1.4186 | 67.6475 | 0.0000 |
| DBSCAN (eps=2.2, min_samples=5) | 2 | 0.3480 | 1.1244 | 68.3906 | 0.3090 |

## 5. Final Model Recommendation
### Recommended Model: KMeans (k=3)

### Justification
- Covers 100% of observations (no excluded noise points), which is important for complete portfolio segmentation.
- Delivers strong and balanced internal validity metrics among full-coverage models.
- Produces interpretable, business-friendly segment sizes:
  - Cluster 0: 65 wines
  - Cluster 1: 51 wines
  - Cluster 2: 62 wines
- Simpler to operationalize and communicate than density-based approaches in this context.

## 6. Key Findings and Insights
### 6.1 Most Differentiating Features Across Clusters
Top features by spread across cluster means:
1. proline
2. magnesium
3. color_intensity
4. alcalinity_of_ash
5. flavanoids

### 6.2 Cluster Characterization (selected features)
- **Cluster 0 (n=65)**: lower proline and color_intensity, moderate flavanoids.
- **Cluster 1 (n=51)**: highest color_intensity, lowest flavanoids, moderate proline.
- **Cluster 2 (n=62)**: highest proline and flavanoids, lower alcalinity_of_ash.

These segments indicate meaningful composition-based differentiation that can support targeted product narratives and category planning.

## 7. Limitations and Next Steps

### 7.1 Known Model Flaws and Limitations
- **Sample Size**: The dataset contains only 178 observations, which may limit the generalization of discovered clusters to larger, real-world wine portfolios.
- **Feature Scope**: Chemical composition alone does not capture market dynamics, customer preferences, regional reputation, or price positioning—factors critical to real product strategy.
- **Metric Limitations**: Silhouette and Davies-Bouldin scores measure geometric properties rather than business value; a "good" statistical cluster may not align with product strategy goals.
- **Hyperparameter Sensitivity**: Model performance is sensitive to distance metrics and hyperparameter choices. DBSCAN's eps/min_samples values significantly altered results (e.g., 30.9% noise at eps=2.2).
- **Assumption of Convexity**: KMeans assumes roughly spherical clusters; wine chemistry may form non-convex product groups not well-captured by this assumption.

### 7.2 Recommended Next Steps
1. **Data Enrichment**
   - Merge chemical composition with external datasets: wine pricing, customer ratings, region provenance, vintage year, and production volume.
   - Acquire sensory evaluation scores (tasting notes, expert ratings) for validation against chemistry-based clusters.

2. **Model Refinement and Comparison**
   - Test alternative clustering algorithms resistant to convexity assumptions (Gaussian Mixture Models, Spectral Clustering, or density-based methods with optimized hyperparameters).
   - Compare results with expert-defined wine categories (e.g., light vs. full-bodied, by region or varietal) to validate discovered clusters against domain knowledge.
   - Perform sensitivity analysis on preprocessing steps: test alternative scaling methods (robust scaling, min-max normalization) and feature selection strategies.

3. **Business Validation**
   - Engage product strategy and sales teams to assess whether the three clusters align with current or desired market positioning.
   - Conduct A/B testing or market research: do customer purchase patterns or satisfaction metrics correlate with the discovered chemical-based segments?
   - Evaluate operational feasibility: can the segmentation be communicated simply to distributors and retailers?

4. **Advanced Analysis**
   - Apply hierarchical clustering dendrograms to identify optimal cut heights and explore multi-resolution segmentation.
   - Use dimensionality reduction (t-SNE or UMAP) for interactive visualization to better understand cluster separation and identify boundary cases.
   - Perform time-series analysis if vintage data is available; assess whether clusters are stable across production years.

5. **Iterate Based on Stakeholder Feedback**
   - Use learnings from business validation to refine the model objective (e.g., prioritize explainability if regulatory or customer transparency is critical).
   - If the current feature set proves insufficient, revisit model selection and feature engineering to achieve greater both business relevance and statistical performance.

## 8. Next Steps / Future Work
1. Add commercial and sensory variables (price tier, ratings, region, tasting notes) to improve business relevance.
2. Validate cluster stability via bootstrapping or repeated resampling.
3. Test Gaussian Mixture Models for probabilistic segment assignment.
4. Build cluster-specific supervised models (optional extension) to test whether segment-aware modeling improves prediction tasks compared with one global model.
5. Partner with domain experts to label segment themes and evaluate actionability.

## 9. Conclusion
The analysis demonstrates that unsupervised learning can reveal practical, interpretable wine segments from chemical data. KMeans (k=3) is the best fit for stakeholder-facing deployment in this project because it balances quality, interpretability, and full-data coverage.

---

## Appendix A: Reproducibility Notes
- Python libraries used: numpy, pandas, scikit-learn
- Dataset source: scikit-learn `load_wine` (UCI Wine)
- Preprocessing: StandardScaler
- Random state for KMeans and PCA: 42
