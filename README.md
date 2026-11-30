# CIS 635: Knowledge Discovery & Data Mining

**Fall 2026**
**School of Computing**
**Grand Valley State University**

This repository is the home page for CIS 635. It collects the lecture slides, reading materials, Jupyter notebooks,
datasets, assignments, and project documents used in the course, organized by week so that materials are easy to find.
Materials from earlier semesters are kept in the [Past Semesters Archive](#past-semesters-archive).

> **Note:** Blackboard remains the official channel for announcements, due dates, submissions, and grades. This
> repository mirrors the course content for convenient browsing.

---

## Introduction

Data is being generated at an unprecedented scale, now measured in zettabytes (one zettabyte is about a billion
terabytes). The world created about 2 zettabytes of data in 2010 and about 123 in 2023, and forecasts point to nearly
400 a year by 2028, driven by social media, IoT sensors, and now generative AI. As data keeps growing in both volume
and velocity, the ability to systematically extract useful knowledge from it has become critically important.

<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="assets/data-growth-dark.svg">
    <img src="assets/data-growth-light.svg" width="720"
         alt="Bar chart of data created worldwide each year: 2 zettabytes in 2010, 64 in 2020, 123 in 2023, and a forecast of 394 in 2028 (Statista, 2024).">
  </picture>
</p>

Data science has emerged as the discipline that asks how best to analyze, interpret, and use large-scale data. This
course introduces the computational methods behind knowledge discovery and data mining, with an emphasis on practical,
data-driven problem solving. Students work through the full process, from raw data to actionable insight: Python for
data science, data preparation and visualization, supervised and unsupervised learning, model evaluation, and clear
communication of results. Examples and projects draw on real-world data from health, bioinformatics, business, and
other domains.

```mermaid
flowchart LR
    A[("Raw data")] --> B["Data preparation<br/>cleaning, scaling, encoding"]
    B --> C["Exploratory analysis<br/>statistics, visualization"]
    C --> D["Modeling<br/>supervised & unsupervised"]
    D --> E["Evaluation<br/>validation, metrics"]
    E --> F(["Knowledge &<br/>actionable insight"])
    E -. iterate .-> B
```

---

## Quick Links

- [Syllabus (Fall 2026)](doc/CIS-635_Syllabus-Fall-2026.pdf) · [Schedule (Fall 2026)](doc/CIS-635_Schedule-Fall-2026.pdf)
- [Tentative Course Schedule](#tentative-course-schedule) · [Weekly Updates](#weekly-updates-fall-2026)
- [Assignments](#assignments) · [Semester Project](#semester-project) · [Notebook Index](#notebook-index) · [Datasets](#datasets)
- [Past Semesters Archive](#past-semesters-archive)

---

## Instructor

- **Instructor:** Dr. Kamrul Hasan
- **Email:** hasanka@gvsu.edu
- **Office Hours:** Online / MAK D-2-216 (schedule by appointment)
- **Meeting Times:** Section 01: T 6:00 pm–8:50 pm; Section 02: MW 4:30 pm–5:45 pm (DCIH 420)

---

## Course Description

This course teaches students to extract knowledge from data by solving real-world analytical problems, emphasizing the
full data mining process, from data preparation to actionable insight, and developing sound judgment in applying data
mining and knowledge discovery methods across domains such as healthcare, life sciences, business, and other applied
areas. Particular emphasis is placed on applications in bioinformatics and health-related data. Students also build
practical skills in Python-based data analysis, data preparation and visualization, predictive modeling, model
evaluation, clustering, dimensionality reduction, association analysis, and neural networks, and gain experience
formulating queries against relational and nonrelational databases while completing end-to-end knowledge discovery
tasks involving real-world datasets.

Major topics include:

- Foundations of knowledge discovery and the data mining process
- Python for data science (NumPy, pandas, matplotlib, seaborn, scikit-learn)
- Descriptive statistics, data visualization, and exploratory data analysis (EDA)
- Data preparation: feature scaling, encoding, similarity and distance measures, feature selection
- Dimensionality reduction (PCA, SVD) and the curse of dimensionality
- Predictive modeling: regression and classification (k-NN, linear and logistic regression, decision trees, ensembles)
- Model evaluation, cross-validation, regularization, and hyperparameter optimization
- Clustering and selecting the number of clusters
- Association analysis and anomaly detection
- Sequence data: document and DNA classification, time-series modeling
- Neural networks and contemporary trends in data mining

---

## Course Learning Outcomes

Upon completion of this course, students will be able to:

- Assess key models, methods, and concepts for data mining and knowledge discovery across domains such as healthcare,
  life sciences, business, and other applied areas.
- Evaluate data mining software and tools for capability, validity, reproducibility, and responsible use.
- Apply statistical and algorithmic methods, including database search programs and advanced techniques, to analyze
  diverse datasets.
- Formulate database queries for common relational and nonrelational databases across health, biomedical, business, and
  other applied domains.
- Wrangle, analyze, and visualize data, primarily using Python, and communicate findings using effective visualizations.
- Identify, build, and evaluate data mining models for their effectiveness and appropriateness, and communicate
  defensible conclusions based on data, model performance, assumptions, and limitations.

---

## Tentative Course Schedule

The course moves through six phases (weeks as taught in Fall 2026):

```mermaid
flowchart LR
    P1["<b>Foundations</b><br/>Weeks 1–2<br/>Python, data types,<br/>statistics"]
    P2["<b>Data preparation & EDA</b><br/>Weeks 3–5<br/>EDA, scaling, distances,<br/>encoding, dimensionality"]
    P3["<b>Supervised learning</b><br/>Weeks 6–10<br/>k-NN, regression, trees,<br/>ensembles, evaluation"]
    P4["<b>Unsupervised learning</b><br/>Week 11<br/>clustering, PCA"]
    P5["<b>Sequence data &<br/>neural networks</b><br/>Weeks 12–14"]
    P6["<b>Projects & final exam</b><br/>Weeks 15–16"]
    P1 --> P2 --> P3 --> P4 --> P5 --> P6
```

> **Note:** This schedule is tentative and subject to change. The topics actually covered each week are listed under
> [Weekly Updates](#weekly-updates-fall-2026).

| Week | Week of | Topic |
|---|---|---|
| 1 | Aug. 31 | Foundations of Knowledge Discovery & the Data Mining Process; Python Basics |
| 2 | Sept. 7 | Core Concepts in Data, Statistics, & Computational Thinking; Descriptive Statistics & Data Visualization |
| 3 | Sept. 14 | Core Concepts in Data, Statistics, & Computational Thinking (cont'd); Exploratory Data Analysis (EDA) I |
| 4 | Sept. 21 | Data Preparation, Similarity & Distance Measures, & Feature Selection; EDA II & Case Studies |
| 5 | Sept. 28 | Dimensionality Reduction; K-Nearest Neighbors |
| 6 | Oct. 5 | Predictive Modeling – Regression |
| 7 | Oct. 12 | Predictive Modeling – Classification I |
| 8 | Oct. 19 | Predictive Modeling – Classification II & Model Evaluation |
| 9 | Oct. 26 | *Fall Break* |
| 10 | Nov. 2 | Clustering |
| 11 | Nov. 9 | Association Analysis & Anomaly Detection |
| 12 | Nov. 16 | Working with Databases & Large Datasets: Relational & Nonrelational Query Formulation, incl. Biomedical & Health Databases |
| 13 | Nov. 23 | Evaluation, Validation, & Interpretation of Results; Sequence Analysis & Modeling (Bioinformatics: BLAST, Hidden Markov Models) |
| 14 | Nov. 30 | Contemporary Topics & Trends in Data Mining: Deep Learning & Neural Networks |
| 15 | Dec. 7 | Applied Knowledge Discovery Across Domains (Health, Bioinformatics, Business); Final Project Presentations & Course Wrap-Up |
| 16 | Dec. 14 | Final Examination & Evaluation Week |

Class instruction ends December 12, 2026. The final exam follows the University final-examination schedule (December
12–19, 2026) and will be announced on Blackboard.

---

## Repository Organization

```text
├── presentation/
│   ├── F26/                 # Fall 2026 lecture slides (current semester)
│   └── <semester>/          # Slides from earlier semesters (see Past Semesters Archive)
├── doc/
│   ├── readings/            # Weekly reading materials
│   ├── eval/                # Assignments
│   └── ...                  # Syllabus, schedule, project guidelines, templates, and group lists
├── notebooks/               # Jupyter notebooks for lectures, labs, and demos
├── data/                    # Datasets used in notebooks and assignments
├── data-student-projects/   # Datasets contributed for student projects
└── README.md                # Course home page (this file)
```

Slide files are numbered `<week>.<part>_<topic>`, so `7.1.2_ML_Linear-Regression-part-2` is Week 7, part 1.2.

---

## Weekly Updates (Fall 2026)

The newest week is listed first.

### Week 14 (Nov. 30): Deep Learning & Neural Networks

- **Notebooks:** [`LogReg_to_NeuralNet_Visual.ipynb`](notebooks/LogReg_to_NeuralNet_Visual.ipynb) (from logistic
  regression to a neural network, visually), [`Classification_breast_cancer_NN.ipynb`](notebooks/Classification_breast_cancer_NN.ipynb),
  [`Regression_Insurance_NN.ipynb`](notebooks/Regression_Insurance_NN.ipynb), [`clothes_classification.ipynb`](notebooks/clothes_classification.ipynb)
- **Project:** [Final presentation instructions](doc/CIS_635_Final_Project_Presentation_Instructions-v2.docx),
  [presentation template](doc/CIS-635-project-presentation-template-v2.pptx),
  [document template](doc/CIS-635-project-document-template-v2.docx)

### Week 13 (Nov. 23): Assignment 4 & Project Check-ins

- **Assignment:** [Assignment 4 – Unsupervised Learning](doc/eval/Assignment4_Unsupervised-Learning.pdf)
- **Project:** [Section 01 check-in presentation schedule](doc/CIS_635_01_Project_Grouping_Organized-checkin-presentation.docx.pdf)

### Week 12 (Nov. 16): Sequence Data – Documents, DNA & Time Series

- **Slides:** [12.1 Document & DNA Classification](presentation/F26/12.1_Doc-DNA_classification.pptx.pdf),
  [12.2 i.i.d. vs. Sequence Data](presentation/F26/12.2_iid-vs-sequence-data-introduction.pptx.pdf)
- **Readings:** [Sequence data modeling](doc/readings/sequence-data-modeling.pdf),
  [Time-series modeling](doc/readings/time-series-modeling.pdf)
- **Notebooks:** [`Classification_DNA_seq.ipynb`](notebooks/Classification_DNA_seq.ipynb),
  [`Classification_documents.ipynb`](notebooks/Classification_documents.ipynb),
  [`time_series_bike_sharing.ipynb`](notebooks/time_series_bike_sharing.ipynb),
  [`time_series_dsb.ipynb`](notebooks/time_series_dsb.ipynb)

### Week 11 (Nov. 9): Unsupervised Learning – Clustering & PCA

- **Slides:** [11.1 Introduction to Unsupervised Learning](presentation/F26/11.1_Introduction_to_Unsupervised_Learning.pptx.pdf),
  [11.2.1 Clustering Algorithms](presentation/F26/11.2.1_Clustering_Algorithms.pptx.pdf),
  [11.2.2 Selecting the Number of Clusters](presentation/F26/11.2.2_Selecting_Number_of_clusters.pptx.pdf),
  [11.3.1 Linear Dimensionality Reduction (PCA)](presentation/F26/11.3.1_Linear_Diamesionality_Reduction-PCA.pptx.pdf)
- **Reading:** [Unsupervised learning](doc/readings/unsupervised-learning.pdf)
- **Assignment:** [Assignment 3 – Classification](doc/eval/Assignment3_Classification.pdf)
- **Notebooks:** [`k_means_clustering.ipynb`](notebooks/k_means_clustering.ipynb),
  [`elbow_method.ipynb`](notebooks/elbow_method.ipynb),
  [`clusters_silhouette_analysis.ipynb`](notebooks/clusters_silhouette_analysis.ipynb),
  [`number_of_clusters_selection.ipynb`](notebooks/number_of_clusters_selection.ipynb),
  [`Classification_digitis_MNIST_pca.ipynb`](notebooks/Classification_digitis_MNIST_pca.ipynb)
- **Computing resources:** [HPC (Clipper) connection guide](doc/readings/HPC-Clipper_Connection_Guide.pdf)

### Week 10 (Nov. 2): Classification II, Model Evaluation & Ensembles

- **Slides:** [10.1 Logistic Regression](presentation/F26/10.1_Logistic_Regression.pptx.pdf),
  [10.2 Classification Metrics & Imbalanced Data](presentation/F26/10.2_Classification_metrics_plus_imbalanced_data.pptx.pdf),
  [10.3 Hyperparameter Optimization (k-NN & Decision Tree)](presentation/F26/10.3_HP_Optimization_knn-DTree.pptx.pdf),
  [10.4 Ensemble Learning](presentation/F26/10.4_Ensemble_learning.pptx.pdf),
  [Connecting to Clipper](presentation/F26/Clipper_Connection.pptx.pdf)
- **Reading:** [Hyperparameter optimization](doc/readings/hyperparameter-optimization.pdf)
- **Notebooks:** [`classification_knn_DTree_HP.ipynb`](notebooks/classification_knn_DTree_HP.ipynb),
  [`Classification_cc_imbalance_data_problem.ipynb`](notebooks/Classification_cc_imbalance_data_problem.ipynb),
  [`Logistic_Regression_Regularizer.ipynb`](notebooks/Logistic_Regression_Regularizer.ipynb),
  [`Regression_Insurance_HpOpt.ipynb`](notebooks/Regression_Insurance_HpOpt.ipynb),
  [`Regression_Insurance_HpOpt_RF.ipynb`](notebooks/Regression_Insurance_HpOpt_RF.ipynb),
  [`Linear_Regression_ensembles.ipynb`](notebooks/Linear_Regression_ensembles.ipynb)

### Week 9 (Oct. 26): Fall Break

No class.

### Week 8 (Oct. 19): Regularization, Model Selection & Decision Trees

- **Slides:** [8.1 Polynomial Regression & Model Regularization](presentation/F26/8.1_Polynomial_Regression_Model_Regularization-part-1.pdf),
  [8.2 Model Selection & Cross-Validation](presentation/F26/8.2_Model_Selection_CV.pptx.pdf),
  [8.3 Decision Trees](presentation/F26/8.3_Decision_Tree.pptx.pdf)
- **Notebooks:** [`Linear_Regression_Regularizer.ipynb`](notebooks/Linear_Regression_Regularizer.ipynb),
  [`Regression_diabetes_LR_Regularization.ipynb`](notebooks/Regression_diabetes_LR_Regularization.ipynb)

### Week 7 (Oct. 12): Linear Regression

- **Slides:** [7.1.1 Linear Regression, Part 1](presentation/F26/7.1.1_ML_Linear-Regression-part-1.pptx.pdf),
  [7.1.2 Linear Regression, Part 2](presentation/F26/7.1.2_ML_Linear-Regression-part-2.pptx.pdf)
- **Assignment:** [Assignment 2 – Regression](doc/eval/Assignment2_Regression.pdf)
- **Notebooks:** [`regression_diabetes_knn_HP.ipynb`](notebooks/regression_diabetes_knn_HP.ipynb),
  [`Regression_diabetes_LR.ipynb`](notebooks/Regression_diabetes_LR.ipynb),
  [`Regression_Insurance_mixed_data_types_LR.ipynb`](notebooks/Regression_Insurance_mixed_data_types_LR.ipynb),
  [`Regression_California_housing_normalization_LR.ipynb`](notebooks/Regression_California_housing_normalization_LR.ipynb)

### Week 6 (Oct. 5): Introduction to Machine Learning & Supervised Learning

- **Slides:** [6.1 Introduction to Machine Learning](presentation/F26/6.1_Introduction_to_ML.pptx.pdf),
  [6.2 Supervised Learning & k-NN Refresher](presentation/F26/6.2_Introduction_Supervised_Learning__KNN-Refresher.pptx.pdf)
- **Readings:** [Predictive modeling – regression](doc/readings/predictive-modeling-regression.pdf),
  [Predictive modeling – classification](doc/readings/predictive-modeling-classification.pdf)
- **Notebooks:** [`Regression_diabetes_kNN.ipynb`](notebooks/Regression_diabetes_kNN.ipynb)

### Week 5 (Sept. 28): Feature Encoding & the Curse of Dimensionality

- **Slides:** [5.1 Feature Encoding](presentation/F26/5.1_Features_encoding-publish.pptx.pdf),
  [5.2.1 Curse of Dimensionality](presentation/F26/5.2.1_Curse-of-diamensionality.pptx.pdf)
- **Reading:** [Feature selection & dimensionality reduction](doc/readings/Feature-selection_Diamensionality-reduction.pdf)
- **Notebooks:** [`Diabetes_EDA_Feature_Selection.ipynb`](notebooks/Diabetes_EDA_Feature_Selection.ipynb),
  [`Comparing_distances_in_HD.ipynb`](notebooks/Comparing_distances_in_HD.ipynb)

### Week 4 (Sept. 21): Data Preparation – Scaling, Distances & Encoding

- **Slides:** [4.1 Feature Scaling](presentation/F26/4.1_Feature_scaling.pptx.pdf),
  [4.2 Vector Space, Distances & k-NN](presentation/F26/4.2_Vector-space_Distances_KNN.pptx.pdf),
  [4.3 Feature Encoding](presentation/F26/4.3_Features_encoding-publish.pptx.pdf)
- **Reading:** [EDA introduction, Part 3](doc/readings/EDA_Introduction_part3.pdf)
- **Project:** Project groups for [Section 01](doc/CIS_635_01_Project_Grouping_Organized.pdf) and
  [Section 02](doc/CIS_635_02_Project_Grouping_Organized.pdf)

### Week 3 (Sept. 14): Exploratory Data Analysis

- **Slides:** [3.1 Introduction to EDA](presentation/F26/3.1_Introduction_to_EDA.pdf),
  [3.2.1 Assignment 1 Overview](presentation/F26/3.2.1_assignment1.pdf),
  [3.2.2 Project Guidelines](presentation/F26/3.2.2_project_guidelines.pdf)
- **Readings:** [EDA introduction, Part 1](doc/readings/EDA_Introduction_part1.pdf),
  [EDA introduction, Part 2](doc/readings/EDA_Introduction_part2.pdf)
- **Assignment:** [Assignment 1 – EDA](doc/eval/Assignment1_EDA.pdf)
- **Project:** [Project guidelines](doc/CIS-635_Project-Guidelines.pdf)
- **Notebooks:** [`Exploratory_Data_Analysis_COVID19.ipynb`](notebooks/Exploratory_Data_Analysis_COVID19.ipynb),
  [`Exploratory_data_Analysis_Retail_part1.ipynb`](notebooks/Exploratory_data_Analysis_Retail_part1.ipynb),
  [`Exploratory_data_Analysis_Retail_part2.ipynb`](notebooks/Exploratory_data_Analysis_Retail_part2.ipynb),
  [`Exploratory_data_Analysis_automobile.ipynb`](notebooks/Exploratory_data_Analysis_automobile.ipynb)

### Week 2 (Sept. 7): Data Growth, Introduction to Data Mining & Statistics

- **Slides:** [2.1 Data Growth Trend](presentation/F26/2.1_Data_Growth_Trend.pdf),
  [2.2 Introduction to Data Mining](presentation/F26/2.2_Introduction_to_Data_Mining.pdf),
  [2.3 Statistics Basics](presentation/F26/2.3_Math_Statistics_Basics.pdf)
- **Reading:** [KDD data modalities & types](doc/readings/w2.1__kdd-data-modalities-types.pdf)
- **Notebooks:** [`Basic_Statistics.ipynb`](notebooks/Basic_Statistics.ipynb)

### Week 1 (Aug. 31): Course Introduction, Development Environment & Python Basics

- **Slides:** [1.1 Course Introduction](presentation/F26/1.1_Course_introduction.pdf),
  [1.2 Development Environment](presentation/F26/1.2_Development_environment.pdf),
  [1.3.1 Everyday Observed Data Modalities](presentation/F26/1.3.1_Everyday_observed_data_modalities.pdf),
  [1.3.2 Basic Data Types](presentation/F26/1.3.2_Basic-data-types.pdf)
- **Reading:** [KDD introduction & Python basics](doc/readings/w1.1__kdd_intro_python_basics.pdf)
- **Notebooks:** [`w1.1__Python_Basics_part1.ipynb`](notebooks/w1.1__Python_Basics_part1.ipynb),
  [`w1.1__Python_Basics_part2.ipynb`](notebooks/w1.1__Python_Basics_part2.ipynb),
  [`Data_processing_introduction_Numpy.ipynb`](notebooks/Data_processing_introduction_Numpy.ipynb),
  [`data_access_from_google_drive.ipynb`](notebooks/data_access_from_google_drive.ipynb)

---

## Assignments

| # | Assignment | Released |
|---|---|---|
| 1 | [Exploratory Data Analysis](doc/eval/Assignment1_EDA.pdf) | Week 3 |
| 2 | [Regression](doc/eval/Assignment2_Regression.pdf) | Week 7 |
| 3 | [Classification](doc/eval/Assignment3_Classification.pdf) | Week 11 |
| 4 | [Unsupervised Learning](doc/eval/Assignment4_Unsupervised-Learning.pdf) | Week 13 |

Due dates are posted on Blackboard. Unless otherwise announced, assignments are due at 11:59 p.m. Eastern Time on the
stated due date.

---

## Semester Project

Students work in groups on an end-to-end knowledge discovery and data mining project. Each group identifies a problem
and associated dataset(s) in a domain of expertise or interest (e.g., health, bioinformatics, or business), carries it
from data preparation to actionable insight, and delivers a final presentation and project documentation. All members
must describe their individual and collective contributions.

- [Project guidelines](doc/CIS-635_Project-Guidelines.pdf); slides: [3.2.2 Project Guidelines](presentation/F26/3.2.2_project_guidelines.pdf)
- Project groups: [Section 01](doc/CIS_635_01_Project_Grouping_Organized.pdf) ·
  [Section 02](doc/CIS_635_02_Project_Grouping_Organized.pdf) ·
  [Section 01 check-in presentation schedule](doc/CIS_635_01_Project_Grouping_Organized-checkin-presentation.docx.pdf)
- [Final presentation instructions](doc/CIS_635_Final_Project_Presentation_Instructions-v2.docx)
- Templates: [project document (.docx)](doc/CIS-635-project-document-template-v2.docx) ·
  [project presentation (.pptx)](doc/CIS-635-project-presentation-template-v2.pptx)
- Datasets contributed for projects: [`data-student-projects/`](data-student-projects/)
- Assignment 1 overview slides: [3.2.1 Assignment 1](presentation/F26/3.2.1_assignment1.pdf) (the assignment itself:
  [Assignment 1 – EDA](doc/eval/Assignment1_EDA.pdf))

---

## Notebook Index

All notebooks, grouped by topic. Each one can be viewed on GitHub or opened directly in Google Colab.

**Python & Data Processing**

| Notebook | Colab |
|---|---|
| [`w1.1__Python_Basics_part1.ipynb`](notebooks/w1.1__Python_Basics_part1.ipynb) | [Open in Colab](https://colab.research.google.com/github/mdkamrulhasan/data_mining_kdd/blob/main/notebooks/w1.1__Python_Basics_part1.ipynb) |
| [`w1.1__Python_Basics_part2.ipynb`](notebooks/w1.1__Python_Basics_part2.ipynb) | [Open in Colab](https://colab.research.google.com/github/mdkamrulhasan/data_mining_kdd/blob/main/notebooks/w1.1__Python_Basics_part2.ipynb) |
| [`Data_processing_introduction_Numpy.ipynb`](notebooks/Data_processing_introduction_Numpy.ipynb) | [Open in Colab](https://colab.research.google.com/github/mdkamrulhasan/data_mining_kdd/blob/main/notebooks/Data_processing_introduction_Numpy.ipynb) |
| [`Data_processing_introduction_Profilers.ipynb`](notebooks/Data_processing_introduction_Profilers.ipynb) | [Open in Colab](https://colab.research.google.com/github/mdkamrulhasan/data_mining_kdd/blob/main/notebooks/Data_processing_introduction_Profilers.ipynb) |
| [`data_access_from_google_drive.ipynb`](notebooks/data_access_from_google_drive.ipynb) | [Open in Colab](https://colab.research.google.com/github/mdkamrulhasan/data_mining_kdd/blob/main/notebooks/data_access_from_google_drive.ipynb) |

**Statistics & Exploratory Data Analysis**

| Notebook | Colab |
|---|---|
| [`Basic_Statistics.ipynb`](notebooks/Basic_Statistics.ipynb) | [Open in Colab](https://colab.research.google.com/github/mdkamrulhasan/data_mining_kdd/blob/main/notebooks/Basic_Statistics.ipynb) |
| [`Exploratory_Data_Analysis_COVID19.ipynb`](notebooks/Exploratory_Data_Analysis_COVID19.ipynb) | [Open in Colab](https://colab.research.google.com/github/mdkamrulhasan/data_mining_kdd/blob/main/notebooks/Exploratory_Data_Analysis_COVID19.ipynb) |
| [`Exploratory_data_Analysis_Retail_part1.ipynb`](notebooks/Exploratory_data_Analysis_Retail_part1.ipynb) | [Open in Colab](https://colab.research.google.com/github/mdkamrulhasan/data_mining_kdd/blob/main/notebooks/Exploratory_data_Analysis_Retail_part1.ipynb) |
| [`Exploratory_data_Analysis_Retail_part2.ipynb`](notebooks/Exploratory_data_Analysis_Retail_part2.ipynb) | [Open in Colab](https://colab.research.google.com/github/mdkamrulhasan/data_mining_kdd/blob/main/notebooks/Exploratory_data_Analysis_Retail_part2.ipynb) |
| [`Exploratory_data_Analysis_automobile.ipynb`](notebooks/Exploratory_data_Analysis_automobile.ipynb) | [Open in Colab](https://colab.research.google.com/github/mdkamrulhasan/data_mining_kdd/blob/main/notebooks/Exploratory_data_Analysis_automobile.ipynb) |
| [`Diabetes_EDA_Feature_Selection.ipynb`](notebooks/Diabetes_EDA_Feature_Selection.ipynb) | [Open in Colab](https://colab.research.google.com/github/mdkamrulhasan/data_mining_kdd/blob/main/notebooks/Diabetes_EDA_Feature_Selection.ipynb) |

**Distances & Dimensionality Reduction**

| Notebook | Colab |
|---|---|
| [`Comparing_distances_in_HD.ipynb`](notebooks/Comparing_distances_in_HD.ipynb) | [Open in Colab](https://colab.research.google.com/github/mdkamrulhasan/data_mining_kdd/blob/main/notebooks/Comparing_distances_in_HD.ipynb) |
| [`Classification_digitis_MNIST_pca.ipynb`](notebooks/Classification_digitis_MNIST_pca.ipynb) | [Open in Colab](https://colab.research.google.com/github/mdkamrulhasan/data_mining_kdd/blob/main/notebooks/Classification_digitis_MNIST_pca.ipynb) |
| [`Classification_digitis_MNIST_SVD.ipynb`](notebooks/Classification_digitis_MNIST_SVD.ipynb) | [Open in Colab](https://colab.research.google.com/github/mdkamrulhasan/data_mining_kdd/blob/main/notebooks/Classification_digitis_MNIST_SVD.ipynb) |

**Regression**

| Notebook | Colab |
|---|---|
| [`Regression_diabetes_kNN.ipynb`](notebooks/Regression_diabetes_kNN.ipynb) | [Open in Colab](https://colab.research.google.com/github/mdkamrulhasan/data_mining_kdd/blob/main/notebooks/Regression_diabetes_kNN.ipynb) |
| [`regression_diabetes_knn_HP.ipynb`](notebooks/regression_diabetes_knn_HP.ipynb) | [Open in Colab](https://colab.research.google.com/github/mdkamrulhasan/data_mining_kdd/blob/main/notebooks/regression_diabetes_knn_HP.ipynb) |
| [`Regression_diabetes_LR.ipynb`](notebooks/Regression_diabetes_LR.ipynb) | [Open in Colab](https://colab.research.google.com/github/mdkamrulhasan/data_mining_kdd/blob/main/notebooks/Regression_diabetes_LR.ipynb) |
| [`Regression_diabetes_LR_Regularization.ipynb`](notebooks/Regression_diabetes_LR_Regularization.ipynb) | [Open in Colab](https://colab.research.google.com/github/mdkamrulhasan/data_mining_kdd/blob/main/notebooks/Regression_diabetes_LR_Regularization.ipynb) |
| [`Regression_Diabetes.ipynb`](notebooks/Regression_Diabetes.ipynb) | [Open in Colab](https://colab.research.google.com/github/mdkamrulhasan/data_mining_kdd/blob/main/notebooks/Regression_Diabetes.ipynb) |
| [`Regression_California_housing_normalization_LR.ipynb`](notebooks/Regression_California_housing_normalization_LR.ipynb) | [Open in Colab](https://colab.research.google.com/github/mdkamrulhasan/data_mining_kdd/blob/main/notebooks/Regression_California_housing_normalization_LR.ipynb) |
| [`Regression_California_housing_normalization_svr.ipynb`](notebooks/Regression_California_housing_normalization_svr.ipynb) | [Open in Colab](https://colab.research.google.com/github/mdkamrulhasan/data_mining_kdd/blob/main/notebooks/Regression_California_housing_normalization_svr.ipynb) |
| [`Regression_Insurance.ipynb`](notebooks/Regression_Insurance.ipynb) | [Open in Colab](https://colab.research.google.com/github/mdkamrulhasan/data_mining_kdd/blob/main/notebooks/Regression_Insurance.ipynb) |
| [`Regression_Insurance_mixed_data_types_LR.ipynb`](notebooks/Regression_Insurance_mixed_data_types_LR.ipynb) | [Open in Colab](https://colab.research.google.com/github/mdkamrulhasan/data_mining_kdd/blob/main/notebooks/Regression_Insurance_mixed_data_types_LR.ipynb) |
| [`Linear_Regression_Regularizer.ipynb`](notebooks/Linear_Regression_Regularizer.ipynb) | [Open in Colab](https://colab.research.google.com/github/mdkamrulhasan/data_mining_kdd/blob/main/notebooks/Linear_Regression_Regularizer.ipynb) |
| [`Linear_Regression_ensembles.ipynb`](notebooks/Linear_Regression_ensembles.ipynb) | [Open in Colab](https://colab.research.google.com/github/mdkamrulhasan/data_mining_kdd/blob/main/notebooks/Linear_Regression_ensembles.ipynb) |
| [`Regression_Insurance_HpOpt.ipynb`](notebooks/Regression_Insurance_HpOpt.ipynb) | [Open in Colab](https://colab.research.google.com/github/mdkamrulhasan/data_mining_kdd/blob/main/notebooks/Regression_Insurance_HpOpt.ipynb) |
| [`Regression_Insurance_HpOpt_RF.ipynb`](notebooks/Regression_Insurance_HpOpt_RF.ipynb) | [Open in Colab](https://colab.research.google.com/github/mdkamrulhasan/data_mining_kdd/blob/main/notebooks/Regression_Insurance_HpOpt_RF.ipynb) |

**Classification**

| Notebook | Colab |
|---|---|
| [`Classification_breast_cancer.ipynb`](notebooks/Classification_breast_cancer.ipynb) | [Open in Colab](https://colab.research.google.com/github/mdkamrulhasan/data_mining_kdd/blob/main/notebooks/Classification_breast_cancer.ipynb) |
| [`Classification_breast_cancer_LR.ipynb`](notebooks/Classification_breast_cancer_LR.ipynb) | [Open in Colab](https://colab.research.google.com/github/mdkamrulhasan/data_mining_kdd/blob/main/notebooks/Classification_breast_cancer_LR.ipynb) |
| [`Logistic_Regression_Regularizer.ipynb`](notebooks/Logistic_Regression_Regularizer.ipynb) | [Open in Colab](https://colab.research.google.com/github/mdkamrulhasan/data_mining_kdd/blob/main/notebooks/Logistic_Regression_Regularizer.ipynb) |
| [`Classification_Insurance_mixed_data_types_LR.ipynb`](notebooks/Classification_Insurance_mixed_data_types_LR.ipynb) | [Open in Colab](https://colab.research.google.com/github/mdkamrulhasan/data_mining_kdd/blob/main/notebooks/Classification_Insurance_mixed_data_types_LR.ipynb) |
| [`classification_knn_DTree_HP.ipynb`](notebooks/classification_knn_DTree_HP.ipynb) | [Open in Colab](https://colab.research.google.com/github/mdkamrulhasan/data_mining_kdd/blob/main/notebooks/classification_knn_DTree_HP.ipynb) |
| [`Classification_cc_imbalance_data_problem.ipynb`](notebooks/Classification_cc_imbalance_data_problem.ipynb) | [Open in Colab](https://colab.research.google.com/github/mdkamrulhasan/data_mining_kdd/blob/main/notebooks/Classification_cc_imbalance_data_problem.ipynb) |
| [`Classification_digitis_MNIST.ipynb`](notebooks/Classification_digitis_MNIST.ipynb) | [Open in Colab](https://colab.research.google.com/github/mdkamrulhasan/data_mining_kdd/blob/main/notebooks/Classification_digitis_MNIST.ipynb) |

**Clustering**

| Notebook | Colab |
|---|---|
| [`k_means_clustering.ipynb`](notebooks/k_means_clustering.ipynb) | [Open in Colab](https://colab.research.google.com/github/mdkamrulhasan/data_mining_kdd/blob/main/notebooks/k_means_clustering.ipynb) |
| [`elbow_method.ipynb`](notebooks/elbow_method.ipynb) | [Open in Colab](https://colab.research.google.com/github/mdkamrulhasan/data_mining_kdd/blob/main/notebooks/elbow_method.ipynb) |
| [`clusters_silhouette_analysis.ipynb`](notebooks/clusters_silhouette_analysis.ipynb) | [Open in Colab](https://colab.research.google.com/github/mdkamrulhasan/data_mining_kdd/blob/main/notebooks/clusters_silhouette_analysis.ipynb) |
| [`number_of_clusters_selection.ipynb`](notebooks/number_of_clusters_selection.ipynb) | [Open in Colab](https://colab.research.google.com/github/mdkamrulhasan/data_mining_kdd/blob/main/notebooks/number_of_clusters_selection.ipynb) |

**Association Analysis**

| Notebook | Colab |
|---|---|
| [`Association_rules.ipynb`](notebooks/Association_rules.ipynb) | [Open in Colab](https://colab.research.google.com/github/mdkamrulhasan/data_mining_kdd/blob/main/notebooks/Association_rules.ipynb) |
| [`Association_rules_mining_market_basket_analysis.ipynb`](notebooks/Association_rules_mining_market_basket_analysis.ipynb) | [Open in Colab](https://colab.research.google.com/github/mdkamrulhasan/data_mining_kdd/blob/main/notebooks/Association_rules_mining_market_basket_analysis.ipynb) |
| [`Market_basket_analysis.ipynb`](notebooks/Market_basket_analysis.ipynb) | [Open in Colab](https://colab.research.google.com/github/mdkamrulhasan/data_mining_kdd/blob/main/notebooks/Market_basket_analysis.ipynb) |

**Sequence & Time-Series Data**

| Notebook | Colab |
|---|---|
| [`Classification_DNA_seq.ipynb`](notebooks/Classification_DNA_seq.ipynb) | [Open in Colab](https://colab.research.google.com/github/mdkamrulhasan/data_mining_kdd/blob/main/notebooks/Classification_DNA_seq.ipynb) |
| [`Classification_documents.ipynb`](notebooks/Classification_documents.ipynb) | [Open in Colab](https://colab.research.google.com/github/mdkamrulhasan/data_mining_kdd/blob/main/notebooks/Classification_documents.ipynb) |
| [`time_series_bike_sharing.ipynb`](notebooks/time_series_bike_sharing.ipynb) | [Open in Colab](https://colab.research.google.com/github/mdkamrulhasan/data_mining_kdd/blob/main/notebooks/time_series_bike_sharing.ipynb) |
| [`time_series_dsb.ipynb`](notebooks/time_series_dsb.ipynb) | [Open in Colab](https://colab.research.google.com/github/mdkamrulhasan/data_mining_kdd/blob/main/notebooks/time_series_dsb.ipynb) |

**Neural Networks**

| Notebook | Colab |
|---|---|
| [`LogReg_to_NeuralNet_Visual.ipynb`](notebooks/LogReg_to_NeuralNet_Visual.ipynb) | [Open in Colab](https://colab.research.google.com/github/mdkamrulhasan/data_mining_kdd/blob/main/notebooks/LogReg_to_NeuralNet_Visual.ipynb) |
| [`Classification_breast_cancer_NN.ipynb`](notebooks/Classification_breast_cancer_NN.ipynb) | [Open in Colab](https://colab.research.google.com/github/mdkamrulhasan/data_mining_kdd/blob/main/notebooks/Classification_breast_cancer_NN.ipynb) |
| [`Regression_Insurance_NN.ipynb`](notebooks/Regression_Insurance_NN.ipynb) | [Open in Colab](https://colab.research.google.com/github/mdkamrulhasan/data_mining_kdd/blob/main/notebooks/Regression_Insurance_NN.ipynb) |
| [`clothes_classification.ipynb`](notebooks/clothes_classification.ipynb) | [Open in Colab](https://colab.research.google.com/github/mdkamrulhasan/data_mining_kdd/blob/main/notebooks/clothes_classification.ipynb) |

---

## Datasets

| Folder | Contents |
|---|---|
| [`association/`](data/association/) | Restaurant orders and product prices (market-basket analysis) |
| [`automobile/`](data/automobile/) | Automobile specifications (EDA) |
| [`bike-sharing/`](data/bike-sharing/) | Daily and hourly bike-sharing counts (time series) |
| [`climate-change/`](data/climate-change/) | Climate distortion by country and region |
| [`covid-19/`](data/covid-19/) | COVID-19 infections and vaccinations (EDA) |
| [`credit_card/`](data/credit_card/) | Credit card transactions (imbalanced classification) |
| [`dental_implant_failure/`](data/dental_implant_failure/) | Dental implant failure records |
| [`diabetes/`](data/diabetes/) | Diabetes health indicators (BRFSS 2015) and diabetes data |
| [`employee-retension/`](data/employee-retension/) | Employee retention |
| [`forest-fires/`](data/forest-fires/) | Forest fires (UCI) with attribute descriptions |
| [`genome/`](data/genome/) | DNA sequences: human, chimpanzee, dog (sequence classification) |
| [`medical-cost/`](data/medical-cost/) | Medical insurance costs (regression) |
| [`miscellaneous/`](data/miscellaneous/) | Male and female names (NLTK) |
| [`recomm/`](data/recomm/) | Movies and ratings (recommendation) |
| [`retail/`](data/retail/) | Retail store sales, store, and feature data (EDA) |
| [`salaries/`](data/salaries/) | Salary data |
| [`vacation-place/`](data/vacation-place/) | Vacation place preferences |
| [`wildfire/`](data/wildfire/) | U.S. wildfire records (FPA FOD), filtered by fire size |
| [`Wholesale_customers_data.csv`](data/Wholesale_customers_data.csv) | Wholesale customer spending (clustering) |
| [`airline_passengers.csv`](data/airline_passengers.csv) | Monthly airline passengers (time series) |
| [`shampoo.csv`](data/shampoo.csv) | Monthly shampoo sales (time series) |

---

## Past Semesters Archive

Lecture slides from earlier offerings of CIS 635 are kept by semester. Topics and ordering changed over time, so these
are useful for review and alternative explanations; use the Fall 2026 materials above for the current course. Click a
semester to expand it.

<details>
<summary><strong>Winter 2025</strong> — <a href="presentation/winter-2025/"><code>presentation/winter-2025/</code></a></summary>

| Week | Slides |
|---|---|
| 1 | [1.1 Course introduction](presentation/winter-2025/1.1_Course_introduction.pptx.pdf)<br>[1.2 Development environment](presentation/winter-2025/1.2_Development_environment.pptx.pdf)<br>[1.3 Math Linear Algebra](presentation/winter-2025/1.3_Math_Linear_Algebra.pptx.pdf) |
| 2 | [2.1.1 Everyday observed data types](presentation/winter-2025/2.1.1_Everyday_observed_data_types.pptx.pdf)<br>[2.1.2 Data encoding](presentation/winter-2025/2.1.2_Data_encoding.pptx.pdf)<br>[2.2.1 Math Statistics Basics](presentation/winter-2025/2.2.1_Math_Statistics_Basics.pptx.pdf)<br>[2.2.2 Math Probability Theory part 1](presentation/winter-2025/2.2.2_Math_Probability_Theory_part_1.pptx.pdf) |
| 4 | [4.1 Table joins](presentation/winter-2025/4.1_Table_joins.pptx.pdf)<br>[4.2.1 ML Introduction gradient descent](presentation/winter-2025/4.2.1_ML_Introduction_gradient_descent.pdf) |
| 5 | [5.1 Polynomial Regression Model Regularization](presentation/winter-2025/5.1._Polynomial_Regression_Model_Regularization.pdf) |
| 6 | [6.1 Model Selection & Cross-Validation](presentation/winter-2025/6.1_Model_Selection_CV.pptx.pdf) |
| 7 | [7.1 Regression vs. Classification](presentation/winter-2025/7.1_Regression_vs_classification.pptx.pdf)<br>[7.2 Decision Tree](presentation/winter-2025/7.2_Decision_Tree.pptx.pdf)<br>[7.3 Ensemble learning](presentation/winter-2025/7.3_Ensemble_learning.pptx.pdf) |
| 8 | [8.1 Classification Metrics & imbalanced data](presentation/winter-2025/8.1_Classification_metrics_plus_imbalanced_data.pptx.pdf) |
| 9 | [9.1 Introduction to Unsupervised Learning](presentation/winter-2025/9.1_Introduction_to_Unsupervised_Learning.pptx.pdf)<br>[9.2 Clustering Algorithms](presentation/winter-2025/9.2_Clustering_Algorithms.pptx.pdf)<br>[9.3 Selecting Number of clusters](presentation/winter-2025/9.3_Selecting_Number_of_clusters.pptx.pdf) |
| 10 | [10.1 Linear Dimensionality Reduction (PCA)](presentation/winter-2025/10.1_Linear_Diamesionality_Reduction-PCA.pptx.pdf)<br>[10.2 Linear Dimensionality (SVD)](presentation/winter-2025/10.2_Linear_Diamesionality_SVD.pptx.pdf) |
| 11 | [11.1 Sequence data modeling: Documents & DNA](presentation/winter-2025/11.1_Sequence_data_modeling_Doc-DNA.pptx.pdf)<br>[11.2 Time series modeling](presentation/winter-2025/11.2_Time_series_modeling.pptx.pdf) |
| 12 | [12.1 Association Learning](presentation/winter-2025/12.1_Association_Learning.pptx.pdf) |
| 13 | [13.1 Course Review Week](presentation/winter-2025/13.1_Course_Review_Week.pptx.pdf) |

</details>

<details>
<summary><strong>Fall 2024 – Section 02</strong> — <a href="presentation/F24-CIS-635-02/"><code>presentation/F24-CIS-635-02/</code></a></summary>

| Week | Slides |
|---|---|
| 1 | [1.1 Course introduction](presentation/F24-CIS-635-02/1.1_Course_introduction.pptx.pdf)<br>[1.2 Development environment](presentation/F24-CIS-635-02/1.2_Development_environment.pptx.pdf)<br>[1.3 Math Linear Algebra](presentation/F24-CIS-635-02/1.3_Math_Linear_Algebra.pptx.pdf) |
| 2 | [2.1 Everyday observed data types](presentation/F24-CIS-635-02/2.1_Everyday_observed_data_types.pptx.pdf)<br>[2.2 Math Statistics Basics](presentation/F24-CIS-635-02/2.2_Math_Statistics_Basics.pptx.pdf) |
| 3 | [3.1 Introduction to Data Mining](presentation/F24-CIS-635-02/3.1_Introduction_to_Data_Mining.pptx.pdf)<br>[3.2 Math Probability Theory part 1](presentation/F24-CIS-635-02/3.2_Math_Probability_Theory_part_1.pptx.pdf) |
| 4 | [4.1 Math Probability Theory part 2](presentation/F24-CIS-635-02/4.1_Math_Probability_Theory_part_2.pptx)<br>[4.2 Table joins](presentation/F24-CIS-635-02/4.2_Table_joins.pptx.pdf) |
| 6 | [6.1 Project policies](presentation/F24-CIS-635-02/6.1_Project_policies.pdf)<br>[6.2 ML Introduction k-NN to Linear Regression](presentation/F24-CIS-635-02/6.2_ML_Introduction_k-NN_to_LR.pdf) |
| 7 | [7.1 Regression vs. Classification](presentation/F24-CIS-635-02/7.1_Regression_vs_classification.pptx.pdf) |
| 8 | [8.1 Classification Metrics & imbalanced data](presentation/F24-CIS-635-02/8.1_Classification_metric_plus_imbalanced_data.pptx.pdf)<br>[8.2 Decision Tree](presentation/F24-CIS-635-02/8.2_Decision_Tree.pptx.pdf)<br>[8.3 Ensemble learning](presentation/F24-CIS-635-02/8.3_Ensemble_learning.pptx.pdf) |
| 9 | [9.1 SVMs – Maximum-Margin models](presentation/F24-CIS-635-02/9.1_SVMs-maximum_margin_models.pptx.pdf)<br>[9.2 Model Regularization](presentation/F24-CIS-635-02/9.2_Model_Regularization.pptx.pdf)<br>[9.3 Regularization & Hyperparameter Optimization](presentation/F24-CIS-635-02/9.3_Regularizer--Hyperparameter_Optimization_HP.pdf) |
| 10 | [10.1 Unsupervised Learning](presentation/F24-CIS-635-02/10.1_Unsupervised_Learning.pptx.pdf)<br>[10.2 Clustering Algorithms](presentation/F24-CIS-635-02/10.2_Clustering_Algorithms.pptx.pdf)<br>[10.3 Number of clusters](presentation/F24-CIS-635-02/10.3_Number_of_clusters.pptx.pdf) |
| 11 | [11.1 Linear Dimensionality Reduction (PCA)](presentation/F24-CIS-635-02/11.1_Linear_Diamesionality_Reduction-PCA.pptx.pdf)<br>[11.2 Linear Dimensionality (SVD)](presentation/F24-CIS-635-02/11.2_Linear_Diamesionality_SVD.pptx.pdf) |
| 12 | [12.1 Sequence data modeling: Documents & DNA](presentation/F24-CIS-635-02/12.1_Sequence_data_modeling_Doc-DNA.pptx.pdf)<br>[12.2 Time series modeling](presentation/F24-CIS-635-02/12.2_Time_series_modeling.pptx.pdf)<br>[12.3 Sequential cross validation](presentation/F24-CIS-635-02/12.3_Sequential_cross_validation.pptx.pdf) |
| 13 | [13.1 Association Learning](presentation/F24-CIS-635-02/13.1_Association%20Learning.pptx.pdf)<br>[13.2 Neural Network introduction](presentation/F24-CIS-635-02/13.2_NN_introduction.pptx.pdf) |
| 14 | [14.1 Types of Neural Networks](presentation/F24-CIS-635-02/14.1_Types_of_NNs.pptx.pdf) |
| 15 | [15.1 Course Review Week](presentation/F24-CIS-635-02/15.1.Course_Review_Week.pptx.pdf) |

</details>

<details>
<summary><strong>Fall 2024 – Section 04</strong> — <a href="presentation/F24-CIS-635-04/"><code>presentation/F24-CIS-635-04/</code></a></summary>

| Week | Slides |
|---|---|
| 1 | [1.1 Course introduction](presentation/F24-CIS-635-04/1.1_Course_introduction.pptx.pdf)<br>[1.2 Development environment](presentation/F24-CIS-635-04/1.2_Development_environment.pptx.pdf) |
| 2 | [2.1 Math Linear Algebra](presentation/F24-CIS-635-04/2.1_Math_Linear_Algebra.pptx.pdf)<br>[2.2 Math Statistics Basics](presentation/F24-CIS-635-04/2.2_Math_Statistics_Basics.pptx.pdf)<br>[2.3 Everyday observed data types](presentation/F24-CIS-635-04/2.3_Everyday_observed_data_types.pptx.pdf)<br>[2.4 Math Linear Algebra](presentation/F24-CIS-635-04/2.4_Math_Linear_Algebra.pptx.pdf) |
| 3 | [3.1 Introduction to Data Mining](presentation/F24-CIS-635-04/3.1_Introduction_to_Data_Mining.pptx.pdf) |
| 4 | [4.1 Table joins](presentation/F24-CIS-635-04/4.1_Table_joins.pptx)<br>[4.2 Table joins](presentation/F24-CIS-635-04/4.2_Table_joins.pptx.pdf) |
| 5 | [5.1 Math Probability Theory part 1](presentation/F24-CIS-635-04/5.1_Math_Probability_Theory_part_1.pptx.pdf)<br>[5.2 Math Probability Theory part 1](presentation/F24-CIS-635-04/5.2_Math_Probability_Theory_part_1.pptx.pdf) |
| 6 | [6.1 Project policies](presentation/F24-CIS-635-04/6.1_Project_policies-04.pdf)<br>[6.2 ML Introduction k-NN to Linear Regression](presentation/F24-CIS-635-04/6.2_ML_Introduction_k-NN_to_LR.pdf) |
| 8 | [8.1 Regression vs. Classification](presentation/F24-CIS-635-04/8.1_Regression_vs_classification.pptx.pdf) |
| 9 | [9.1 Classification Metrics & imbalanced data](presentation/F24-CIS-635-04/9.1_Classification_metric_plus_imbalanced_data.pptx.pdf)<br>[9.2 Decision Tree](presentation/F24-CIS-635-04/9.2_Decision_Tree.pptx.pdf)<br>[9.3 Ensemble learning](presentation/F24-CIS-635-04/9.3_Ensemble_learning.pptx.pdf)<br>[9.4 SVMs – Maximum-Margin models](presentation/F24-CIS-635-04/9.4_SVMs-maximum_margin_models.pptx.pdf) |
| 10 | [10.1 Unsupervised Learning](presentation/F24-CIS-635-04/10.1_Unsupervised_Learning.pptx.pdf)<br>[10.2 Clustering Algorithms](presentation/F24-CIS-635-04/10.2_Clustering_Algorithms.pptx.pdf)<br>[10.3 Number of clusters](presentation/F24-CIS-635-04/10.3_Number_of_clusters.pptx.pdf) |
| 11 | [11.1 Feature scaling](presentation/F24-CIS-635-04/11.1_Feature_scaling.pptx.pdf)<br>[11.2.1 Linear Dimensionality Reduction (PCA)](presentation/F24-CIS-635-04/11.2.1_Linear_Diamesionality_Reduction-PCA.pptx.pdf)<br>[11.2.2 Linear Dimensionality (SVD)](presentation/F24-CIS-635-04/11.2.2_Linear_Diamesionality_SVD.pptx.pdf)<br>[11.3 Model Selection & Cross-Validation](presentation/F24-CIS-635-04/11.3_Model_Selection_CV.pptx.pdf) |
| 12 | [12.1 Sequence data modeling: Documents & DNA](presentation/F24-CIS-635-04/12.1_Sequence_data_modeling_Doc-DNA.pptx.pdf)<br>[12.2 Time series modeling](presentation/F24-CIS-635-04/12.2_Time_series_modeling.pptx.pdf)<br>[12.3 Sequential cross validation](presentation/F24-CIS-635-04/12.3_Sequential_cross_validation.pptx.pdf) |
| 13 | [13.1 Association Learning](presentation/F24-CIS-635-04/13.1_Association%20Learning.pptx.pdf)<br>[13.2 Neural Network introduction](presentation/F24-CIS-635-04/13.2_NN_introduction.pptx.pdf) |
| 15 | [15.1 Course Review Week](presentation/F24-CIS-635-04/15.1.Course_Review_Week.pptx.pdf) |

</details>

<details>
<summary><strong>Winter 2024 – Section 01</strong> — <a href="presentation/W2024-01/"><code>presentation/W2024-01/</code></a></summary>

| Week | Slides |
|---|---|
| 1 | [1.1 Course introduction](presentation/W2024-01/1.1_Course_introduction.pdf)<br>[1.2 Development environment](presentation/W2024-01/1.2_Development_environment.pdf)<br>[1.3 Math Linear Algebra](presentation/W2024-01/1.3_Math_Linear_Algebra.pptx.pdf) |
| 2 | [2.1 Everyday observed data types](presentation/W2024-01/2.1_Everyday_observed_data_types.pdf)<br>[2.2 Math Statistics Basics](presentation/W2024-01/2.2_Math_Statistics_Basics.pdf)<br>[2.3 Math Probability Theory part 1](presentation/W2024-01/2.3_Math_Probability_Theory_part_1.pdf) |
| 3 | [3.1 Introduction to Data Mining](presentation/W2024-01/3.1_Introduction_to_Data_Mining.pptx.pdf)<br>[3.2 Math Probability Theory part 2](presentation/W2024-01/3.2_Math_Probability_Theory_part_2.pdf) |
| 5 | [5.1 Project policies](presentation/W2024-01/5.1_Project_policies.pdf)<br>[5.2 ML Introduction k-NN to Linear Regression](presentation/W2024-01/5.2_ML_Introduction_k-NN_to_LR.pdf) |
| 6 | [6.1 ML Introduction k-NN to Linear Regression](presentation/W2024-01/6.1_ML_Introduction_k-NN_to_LR.pdf) |
| 7 | [7.1 Classification Metrics & imbalanced data](presentation/W2024-01/7.1_Classification_metric_plus_imbalanced_data.pdf)<br>[7.2 Decision Tree](presentation/W2024-01/7.2_Decision_Tree.pdf)<br>[7.3 SVMs – Maximum-Margin models](presentation/W2024-01/7.3_SVMs-maximum_margin_models.pdf)<br>[7.4 Model Selection & Cross-Validation](presentation/W2024-01/7.4_Model_Selection_CV.pdf) |
| 8 | [8.1 Midterm Review](presentation/W2024-01/8.1_Midterm_reivew.pdf)<br>[8.2 Polynomial Regression Model Regularization](presentation/W2024-01/8.2_Polynomial_Regression_Model_Regularization.pptx.pdf) |
| 9 | [9.1 Unsupervised Learning](presentation/W2024-01/9.1_Unsupervised_Learning.pdf)<br>[9.2 Clustering Algorithms](presentation/W2024-01/9.2_Clustering_Algorithms.pdf)<br>[9.3 Number of clusters](presentation/W2024-01/9.3_Number_of_clusters.pdf) |
| 10 | [10.1 Linear Dimensionality Reduction (PCA)](presentation/W2024-01/10.1_Linear_Diamesionality_Reduction-PCA.pdf)<br>[10.2 Association Learning](presentation/W2024-01/10.2_Association_Learning.pdf) |
| 11 | [11.1 Sequence data modeling: Documents & DNA](presentation/W2024-01/11.1_Sequence_data_modeling_Doc-DNA.pptx.pdf)<br>[11.2 Time series modeling](presentation/W2024-01/11.2_Time_series_modeling.pdf) |
| 12 | [12.1 Neural Network introduction](presentation/W2024-01/12.1_NN_introduction.pdf) |
| 13 | [13.1 Course Review Week](presentation/W2024-01/13.1_Course_Review_Week.pdf) |

</details>

<details>
<summary><strong>Winter 2024 – Section 02</strong> — <a href="presentation/W2024-02/"><code>presentation/W2024-02/</code></a></summary>

| Week | Slides |
|---|---|
| 1 | [1.1 Course introduction](presentation/W2024-02/1.1_Course_introduction.pdf)<br>[1.2 Development environment](presentation/W2024-02/1.2_Development_environment.pdf)<br>[1.3 Math Linear Algebra](presentation/W2024-02/1.3_Math_Linear_Algebra.pptx.pdf) |
| 2 | [2.1 Everyday observed data types](presentation/W2024-02/2.1_Everyday_observed_data_types.pdf)<br>[2.2 Math Statistics Basics](presentation/W2024-02/2.2_Math_Statistics_Basics.pdf) |
| 4 | [4.1 Math Probability Theory part 1](presentation/W2024-02/4.1_Math_Probability_Theory_part_1.pdf)<br>[4.2 Introduction to Data Mining](presentation/W2024-02/4.2_Introduction_to_Data_Mining.pdf) |
| 5 | [5.1 Project policies](presentation/W2024-02/5.1_Project_policies.pdf) |
| 6 | [6.1 ML Introduction k-NN to Linear Regression](presentation/W2024-02/6.1_ML_Introduction_k-NN_to_LR.pdf) |
| 7 | [7.1 Classification Metrics & imbalanced data](presentation/W2024-02/7.1_Classification_metric_plus_imbalanced_data.pdf)<br>[7.2 Decision Tree](presentation/W2024-02/7.2_Decision_Tree.pdf)<br>[7.3 SVMs – Maximum-Margin models](presentation/W2024-02/7.3_SVMs-maximum_margin_models.pdf)<br>[7.4 Model Selection & Cross-Validation](presentation/W2024-02/7.4_Model_Selection_CV.pdf) |
| 9 | [9.1 Unsupervised Learning](presentation/W2024-02/9.1_Unsupervised_Learning.pdf)<br>[9.2 Clustering Algorithms](presentation/W2024-02/9.2_Clustering_Algorithms.pdf)<br>[9.3 Number of clusters](presentation/W2024-02/9.3_Number_of_clusters.pdf) |
| 10 | [10.1 Linear Dimensionality Reduction (PCA)](presentation/W2024-02/10.1_Linear_Diamesionality_Reduction-PCA.pdf)<br>[10.2 Association Learning](presentation/W2024-02/10.2_Association_Learning.pdf) |
| 11 | [11.1 Sequence data modeling: Documents & DNA](presentation/W2024-02/11.1_Sequence_data_modeling_Doc-DNA.pptx.pdf)<br>[11.2 Time series modeling](presentation/W2024-02/11.2_Time_series_modeling.pdf) |
| 12 | [12.1 Neural Network introduction](presentation/W2024-02/12.1_NN_introduction.pdf) |
| 13 | [13.1 Course Review Week](presentation/W2024-02/13.1_Course_Review_Week.pdf) |

</details>

---

## Tools and Technologies

- **Python 3** with Jupyter notebooks (Google Colab or a local Jupyter installation)
- **Data handling and visualization:** NumPy, pandas, matplotlib, seaborn
- **Modeling:** scikit-learn
- **Computing:** GVSU Clipper HPC cluster for larger workloads (see the
  [connection guide](doc/readings/HPC-Clipper_Connection_Guide.pdf))

---

## Recommended References

1. *Data Mining: Concepts and Techniques*, 4th Edition, by Jiawei Han, Jian Pei, and Hanghang Tong, Morgan Kaufmann, 2023.
2. *Data Mining: A Knowledge Discovery Approach* by Witold Pedrycz and collaborators (available online through the GVSU Library).
3. *Introduction to Data Mining*, 2nd Edition, by Pang-Ning Tan, Michael Steinbach, and Vipin Kumar.
4. *Pattern Recognition and Machine Learning* by Christopher M. Bishop.
5. *Fundamentals of Data Visualization* by Claus O. Wilke.
6. *Python Data Visualization Essentials Guide* by Kalilur Rahman.
7. Selected papers from leading data mining and knowledge discovery venues (e.g., KDD, ICDM, CIKM, EMNLP), assigned
   throughout the semester.

---

## Getting Started

Clone the repository:

```bash
git clone https://github.com/mdkamrulhasan/data_mining_kdd.git
cd data_mining_kdd
```

Then open any notebook in `notebooks/` with Jupyter, or use the Colab links in the [Notebook Index](#notebook-index).
Notebooks that read local data expect the `data/` folder to be available. In Colab, see
[`data_access_from_google_drive.ipynb`](notebooks/data_access_from_google_drive.ipynb).

---

## Course Communication

Announcements, due-date changes, submissions, and grades are handled through
[Blackboard](https://lms.gvsu.edu/). Make sure your notification settings let you receive announcements. For questions,
email the instructor or schedule an office-hours appointment.

---

## Academic Honesty and Responsible Use

All students are expected to follow the academic honesty standards of Grand Valley State University and the
[School of Computing academic honesty guidelines](https://www.gvsu.edu/computing/academic-honesty-30.htm). Collaboration
and learning from peers are encouraged, but presenting another person's work as your own is prohibited. For individual
assignments:

- Document collaboration.
- Do not electronically transfer code between students.
- Cite code found on the internet with an active link to the source. External code must not solve the entirety of an
  assigned problem or project.
- You may participate in online forums, but do not post solutions or solicit others to complete your work.
- You are ultimately responsible for all aspects of your submissions and should be able to explain and defend your work.

### Use of Generative AI

Generative AI tools may be used only as permitted for individual course activities and assignments. Students remain
responsible for understanding, validating, and being able to explain all submitted work, including code, analyses,
visualizations, and written material. When AI assistance is used in a permitted manner, students may be required to
disclose the tool used and the nature of the assistance. Specific expectations are provided with each assignment.

---

## Copyright and Attribution

Course materials in this repository were prepared for CIS 635 at Grand Valley State University. Datasets are included
for educational use and remain subject to the terms of their original sources. Please do not redistribute course
materials outside the course without permission.

---

## Feedback

Suggestions and corrections are welcome. Contact the instructor, or open an issue in this repository.
