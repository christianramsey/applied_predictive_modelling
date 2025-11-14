# CLAUDE.md - Applied Predictive Modelling Repository

## Repository Overview

This repository is dedicated to **applied predictive modelling** projects, focusing on practical implementation of machine learning and statistical models for predictive analytics.

**Purpose**: Build, evaluate, and deploy predictive models for various use cases including classification, regression, time series forecasting, and other supervised learning tasks.

## Project Structure (To Be Established)

```
applied_predictive_modelling/
├── data/
│   ├── raw/              # Original, immutable data
│   ├── processed/        # Cleaned and transformed data
│   └── external/         # External reference data
├── notebooks/
│   ├── exploratory/      # EDA and initial analysis
│   ├── modeling/         # Model development notebooks
│   └── evaluation/       # Model evaluation and comparison
├── src/
│   ├── data/             # Data processing scripts
│   ├── features/         # Feature engineering
│   ├── models/           # Model definitions and training
│   └── evaluation/       # Evaluation metrics and utilities
├── models/               # Trained model artifacts
├── reports/              # Generated analysis and reports
├── tests/                # Unit and integration tests
├── config/               # Configuration files
├── requirements.txt      # Python dependencies (if using Python)
├── environment.yml       # Conda environment (alternative)
├── DESCRIPTION           # R package dependencies (if using R)
└── README.md             # Project documentation
```

## Technology Stack

### Likely Languages & Frameworks
- **R**: tidyverse, caret, tidymodels, MLmetrics, recipes
- **Python**: scikit-learn, pandas, numpy, matplotlib, seaborn
- **Notebooks**: Jupyter, R Markdown
- **Version Control**: Git/GitHub

### Data Science Standards
- Follow reproducible research principles
- Document all data transformations
- Track model experiments and results
- Version control models and datasets (using DVC if needed)

## Development Workflows

### 1. Data Preparation Workflow
```
1. Load raw data from data/raw/
2. Perform EDA in notebooks/exploratory/
3. Create preprocessing scripts in src/data/
4. Save processed data to data/processed/
5. Document data dictionary and transformations
```

### 2. Feature Engineering Workflow
```
1. Identify potential features from EDA
2. Create feature engineering functions in src/features/
3. Test features independently
4. Document feature definitions and rationale
5. Store feature sets for reproducibility
```

### 3. Model Development Workflow
```
1. Define baseline model
2. Implement model training in src/models/
3. Track experiments (hyperparameters, metrics, etc.)
4. Perform cross-validation
5. Save model artifacts to models/
6. Document model architecture and performance
```

### 4. Model Evaluation Workflow
```
1. Define evaluation metrics (accuracy, precision, recall, RMSE, etc.)
2. Create holdout test set
3. Compare models using consistent metrics
4. Generate evaluation reports
5. Document limitations and recommendations
```

## Key Conventions for AI Assistants

### Data Handling
1. **Never commit large data files** - Use .gitignore for data/ directory
2. **Always validate data** - Check for missing values, outliers, data types
3. **Document data sources** - Include origin, date, and any preprocessing
4. **Use relative paths** - Ensure code is portable across environments
5. **Separate concerns** - Keep data loading, processing, and analysis separate

### Code Quality
1. **Write modular code** - Functions should do one thing well
2. **Add docstrings** - Document all functions with parameters and return types
3. **Use meaningful names** - Variables and functions should be self-documenting
4. **Include type hints** (Python) or roxygen comments (R)
5. **Write tests** - At minimum, test data processing and critical functions

### Model Development
1. **Set random seeds** - Ensure reproducibility (use consistent seed across project)
2. **Track experiments** - Log hyperparameters, metrics, and model versions
3. **Use cross-validation** - Avoid overfitting with proper validation
4. **Document assumptions** - State model assumptions and limitations clearly
5. **Save preprocessing steps** - Pipelines should include all transformations

### Version Control
1. **Commit frequently** - Small, focused commits with clear messages
2. **Branch naming**: `feature/descriptive-name` or `model/algorithm-name`
3. **Never commit credentials** - Use environment variables or config files
4. **Use .gitignore** - Exclude data files, models, notebooks checkpoints, cache
5. **Tag releases** - Version significant model iterations

### Notebook Standards
1. **Clear structure** - Use markdown headers to organize sections
2. **Restart & run all** - Ensure notebooks run top-to-bottom
3. **Document decisions** - Explain why certain approaches were chosen
4. **Clean output** - Clear unnecessary output before committing
5. **Extract to scripts** - Move production code from notebooks to src/

### Performance Metrics
Common metrics to track based on problem type:
- **Classification**: Accuracy, Precision, Recall, F1-Score, ROC-AUC, Confusion Matrix
- **Regression**: RMSE, MAE, R², MAPE
- **Time Series**: MASE, RMSSE, Forecast bias
- **Cross-validation**: K-fold scores, stratified sampling

### Configuration Management
1. **Use config files** - Store hyperparameters, paths, and settings in config/
2. **Environment variables** - For sensitive information and deployment settings
3. **Document dependencies** - Keep requirements.txt or environment.yml updated
4. **Pin versions** - Specify exact package versions for reproducibility

## File Naming Conventions

### Scripts
- Use snake_case: `preprocess_data.py`, `train_model.R`
- Prefix with numbers for order: `01_load_data.py`, `02_clean_data.py`
- Be descriptive: `feature_engineering_time_series.py`

### Notebooks
- Include date: `2025-11-14_exploratory_analysis.ipynb`
- Include purpose: `modeling_random_forest_v1.Rmd`
- Version iterations: `evaluation_final_model_v2.ipynb`

### Data Files
- Include date and version: `customer_data_2025-11-14_v1.csv`
- Describe content: `processed_features_train.parquet`
- Use consistent extensions: `.csv`, `.parquet`, `.feather`, `.rds`

### Model Files
- Include algorithm and version: `random_forest_v1.pkl`, `xgboost_final.rds`
- Include date: `model_2025-11-14.joblib`
- Store metadata separately: `model_v1_metadata.json`

## Git Ignore Recommendations

```gitignore
# Data files
data/raw/*
data/processed/*
data/external/*
*.csv
*.xlsx
*.parquet
*.feather

# Model artifacts
models/*
*.pkl
*.joblib
*.h5
*.rds

# Notebooks
.ipynb_checkpoints/
*-checkpoint.ipynb

# Python
__pycache__/
*.py[cod]
*$py.class
.Python
venv/
env/
.venv

# R
.Rproj.user/
.Rhistory
.RData
.Ruserdata
*.Rproj

# IDE
.vscode/
.idea/
*.swp

# OS
.DS_Store
Thumbs.db

# Logs
*.log
logs/

# Temporary files
tmp/
temp/
```

## Common Commands & Workflows

### Setting Up Environment (Python)
```bash
# Create virtual environment
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt

# Freeze current environment
pip freeze > requirements.txt
```

### Setting Up Environment (R)
```R
# Install required packages
install.packages("renv")
renv::init()  # Initialize project environment
renv::snapshot()  # Save environment state
renv::restore()  # Restore environment
```

### Running Tests
```bash
# Python
pytest tests/

# R
Rscript -e "testthat::test_dir('tests')"
```

### Training Models
```bash
# Should be structured as scripts in src/models/
python src/models/train_model.py --config config/model_config.yaml
Rscript src/models/train_model.R
```

## Best Practices for Predictive Modeling

### 1. Data Splitting
- **Training set**: 60-80% for model training
- **Validation set**: 10-20% for hyperparameter tuning
- **Test set**: 10-20% for final evaluation (never touch until final assessment)
- Use stratified splitting for imbalanced datasets
- Consider temporal splits for time series data

### 2. Feature Engineering
- Create features based on domain knowledge
- Use automated feature selection when appropriate
- Document feature importance and selection criteria
- Test features on validation set, not training set
- Consider feature interactions and polynomial features

### 3. Model Selection
- Start with simple baseline models
- Try multiple algorithms (tree-based, linear, ensemble)
- Use ensemble methods for improved performance
- Consider model interpretability requirements
- Balance complexity vs. performance

### 4. Hyperparameter Tuning
- Use grid search or random search
- Leverage Bayesian optimization for complex spaces
- Validate on separate validation set
- Document tuning process and results
- Avoid overfitting to validation set

### 5. Model Evaluation
- Always use holdout test set for final evaluation
- Report multiple metrics (not just accuracy)
- Include confidence intervals when possible
- Analyze errors and failure modes
- Compare against baseline and business requirements

### 6. Model Deployment Considerations
- Save preprocessing pipelines with models
- Version models and track lineage
- Document input/output specifications
- Include model monitoring plan
- Consider inference speed and resource requirements

## Documentation Requirements

### README.md Should Include:
- Project overview and objectives
- Installation instructions
- Usage examples
- Results summary
- Contributors and acknowledgments

### Code Documentation:
- Module-level docstrings explaining purpose
- Function docstrings with parameters and returns
- Inline comments for complex logic
- Type hints/annotations where applicable

### Model Documentation:
- Model architecture and algorithm
- Hyperparameters used
- Training data characteristics
- Performance metrics
- Known limitations
- Deployment instructions

## Security & Privacy

1. **Never commit sensitive data** - PII, credentials, API keys
2. **Anonymize data** - Remove or hash identifying information
3. **Use environment variables** - For configuration and secrets
4. **Follow data governance** - Comply with regulations (GDPR, CCPA, etc.)
5. **Audit data access** - Log who accesses what data when

## Resources & References

### Books
- "Applied Predictive Modeling" by Max Kuhn & Kjell Johnson
- "The Elements of Statistical Learning" by Hastie, Tibshirani & Friedman
- "Hands-On Machine Learning" by Aurélien Géron

### Online Resources
- Scikit-learn documentation: https://scikit-learn.org/
- Tidymodels: https://www.tidymodels.org/
- MLflow for experiment tracking: https://mlflow.org/
- Papers with Code: https://paperswithcode.com/

## Troubleshooting

### Common Issues
1. **Overfitting**: Reduce model complexity, add regularization, get more data
2. **Underfitting**: Increase model complexity, add features, remove regularization
3. **Data leakage**: Check for information from test set in training
4. **Imbalanced classes**: Use stratified sampling, class weights, or resampling
5. **Slow training**: Reduce data size, simplify model, use sampling

## AI Assistant Guidelines

When working in this repository:

1. **Ask clarifying questions** about:
   - Problem type (classification, regression, etc.)
   - Target variable and success metrics
   - Data availability and quality
   - Deployment requirements
   - Interpretability needs

2. **Propose structure** if files are missing:
   - Suggest creating appropriate directories
   - Recommend necessary configuration files
   - Propose testing framework

3. **Follow conventions**:
   - Use established naming patterns
   - Maintain consistent code style
   - Document all changes
   - Write tests for new functionality

4. **Prioritize reproducibility**:
   - Set random seeds
   - Document environment
   - Version control everything
   - Make code portable

5. **Communicate clearly**:
   - Explain modeling choices
   - Report metrics with context
   - Highlight limitations
   - Suggest improvements

## Changelog

### 2025-11-14
- Initial CLAUDE.md created
- Established project structure and conventions
- Defined workflows and best practices

---

**Last Updated**: 2025-11-14
**Maintained By**: AI Assistants and Project Contributors
**Version**: 1.0.0
