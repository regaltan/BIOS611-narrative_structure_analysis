BIOS611-narrative_structure_analysis

Visualizing Narrative Structure in Literature (BIOS 611 Final Project)

Overview
This project applies unsupervised machine learning techniques (BERT embeddings, t-SNE, and PHATE) to explore the semantic structure and narrative flow of long-form fiction. The analysis covers The Mahabharata, The Night Land, and the Sherlock Holmes series.

Prerequisites
* Docker
* Make

How to Run
This pipeline is fully containerized to ensure reproducibility. Follow these steps to generate the analysis and view the final report.

1. Build the Environment
In your termina, build the Docker image with all dependencies (Python 3.10, PHATE, etc.):
"make image"

2. Run the Analysis
Run the visualization pipeline to generate the plots:
"make project"

3. View the final report
Launch the Jupyter Lab instance to view Final_Report.ipynb:
"make report"





Project Structure

    Dockerfile: Defines the reproducible Python environment.

    Makefile: Automates the build and run commands.

    scripts/make_figures.py: Main script for generating t-SNE and PHATE visualizations.

    Final_Report.ipynb: The narrative analysis and final figures.

    derived_data/: Contains pre-computed coordinates (frozen data).

    figures/: Output directory for generated and annotated plots.