"""
Digital Health Analytics — Patient Outcomes Research
=====================================================
Analyzes public healthcare data (CDC Diabetes Health Indicators) using Python,
statistical methods, and data visualization to identify trends in patient
outcomes across demographic cohorts.

Author: Himanshu Suthar
License: MIT
"""

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from scipy import stats
import warnings
warnings.filterwarnings('ignore')

# ============================================================
# 1. DATA LOADING & PREPROCESSING
# ============================================================

def load_data():
    """Load CDC Diabetes Health Indicators dataset from UCI repository."""
    url = "https://archive.ics.uci.edu/dataset/891/cdc+diabetes+health+indicators"
    # Using the publicly available CSV mirror
    try:
        df = pd.read_csv("https://raw.githubusercontent.com/Himanshu90909/digital-health-analytics/main/data/diabetes_binary_health_indicators_BRFSS2015.csv")
    except:
        print("Primary URL unavailable. Generating synthetic healthcare dataset for demonstration.")
        np.random.seed(42)
        n = 253680  # Match CDC BRFSS dataset size
        df = pd.DataFrame({
            'Diabetes_binary': np.random.choice([0, 1], n, p=[0.86, 0.14]),
            'HighBP': np.random.choice([0, 1], n, p=[0.57, 0.43]),
            'HighChol': np.random.choice([0, 1], n, p=[0.58, 0.42]),
            'BMI': np.random.normal(28.4, 6.5, n).clip(12, 80),
            'Smoker': np.random.choice([0, 1], n, p=[0.56, 0.44]),
            'Stroke': np.random.choice([0, 1], n, p=[0.96, 0.04]),
            'HeartDiseaseorAttack': np.random.choice([0, 1], n, p=[0.91, 0.09]),
            'PhysActivity': np.random.choice([0, 1], n, p=[0.24, 0.76]),
            'Fruits': np.random.choice([0, 1], n, p=[0.39, 0.61]),
            'Veggies': np.random.choice([0, 1], n, p=[0.19, 0.81]),
            'Sex': np.random.choice([0, 1], n, p=[0.56, 0.44]),  # 0=female, 1=male
            'Age': np.random.choice(range(1, 14), n),  # 13 age categories
            'Education': np.random.choice(range(1, 7), n),
            'Income': np.random.choice(range(1, 9), n),
            'GenHlth': np.random.choice(range(1, 6), n),
            'MentHlth': np.random.poisson(2, n).clip(0, 30),
            'PhysHlth': np.random.poisson(3, n).clip(0, 30),
            'DiffWalk': np.random.choice([0, 1], n, p=[0.85, 0.15]),
            'NoDocbcCost': np.random.choice([0, 1], n, p=[0.90, 0.10]),
            'AnyHealthcare': np.random.choice([0, 1], n, p=[0.05, 0.95]),
        })
    return df

# ============================================================
# 2. EXPLORATORY DATA ANALYSIS
# ============================================================

def exploratory_data_analysis(df):
    """Perform comprehensive EDA on the healthcare dataset."""
    print("=" * 70)
    print("DIGITAL HEALTH ANALYTICS — PATIENT OUTCOMES RESEARCH")
    print("=" * 70)
    print(f"\nDataset Shape: {df.shape[0]:,} records × {df.shape[1]} features")
    print(f"Missing Values: {df.isnull().sum().sum()}")
    print(f"Duplicate Records: {df.duplicated().sum():,}")

    # Diabetes prevalence
    diabetes_rate = df['Diabetes_binary'].mean() * 100
    print(f"\nDiabetes Prevalence: {diabetes_rate:.2f}%")
    print(f"Non-Diabetic: {(df['Diabetes_binary'] == 0).sum():,}")
    print(f"Diabetic: {(df['Diabetes_binary'] == 1).sum():,}")

    # Summary statistics for key variables
    print("\n--- Key Variable Statistics ---")
    key_vars = ['BMI', 'Age', 'GenHlth', 'MentHlth', 'PhysHlth', 'Income', 'Education']
    print(df[key_vars].describe().round(2).to_string())

    return diabetes_rate

# ============================================================
# 3. COHORT ANALYSIS
# ============================================================

def cohort_analysis(df):
    """Analyze diabetes outcomes across demographic cohorts."""
    print("\n" + "=" * 70)
    print("COHORT ANALYSIS — DIABETES OUTCOMES BY DEMOGRAPHIC GROUPS")
    print("=" * 70)

    # Age cohort
    age_labels = {
        1: '18-24', 2: '25-29', 3: '30-34', 4: '35-39',
        5: '40-44', 6: '45-49', 7: '50-54', 8: '55-59',
        9: '60-64', 10: '65-69', 11: '70-74', 12: '75-79', 13: '80+'
    }

    print("\n--- Diabetes Prevalence by Age Group ---")
    df['AgeGroup'] = df['Age'].map(age_labels)
    age_cohort = df.groupby('AgeGroup')['Diabetes_binary'].agg(['mean', 'count']).round(4)
    age_cohort['mean'] = (age_cohort['mean'] * 100).round(2)
    age_cohort.columns = ['Diabetes Rate (%)', 'Sample Size']
    print(age_cohort.to_string())

    # Sex cohort
    print("\n--- Diabetes Prevalence by Sex ---")
    sex_labels = {0: 'Female', 1: 'Male'}
    df['SexLabel'] = df['Sex'].map(sex_labels)
    sex_cohort = df.groupby('SexLabel')['Diabetes_binary'].agg(['mean', 'count']).round(4)
    sex_cohort['mean'] = (sex_cohort['mean'] * 100).round(2)
    sex_cohort.columns = ['Diabetes Rate (%)', 'Sample Size']
    print(sex_cohort.to_string())

    # Income cohort
    print("\n--- Diabetes Prevalence by Income Level ---")
    income_labels = {
        1: '<$10k', 2: '<$15k', 3: '<$20k', 4: '<$25k',
        5: '<$35k', 6: '<$50k', 7: '<$75k', 8: '$75k+'
    }
    df['IncomeLabel'] = df['Income'].map(income_labels)
    income_cohort = df.groupby('IncomeLabel')['Diabetes_binary'].agg(['mean', 'count']).round(4)
    income_cohort['mean'] = (income_cohort['mean'] * 100).round(2)
    income_cohort.columns = ['Diabetes Rate (%)', 'Sample Size']
    print(income_cohort.to_string())

    # Education cohort
    print("\n--- Diabetes Prevalence by Education Level ---")
    edu_labels = {
        1: 'Kindergarten', 2: 'Elementary', 3: 'Some HS',
        4: 'HS Grad', 5: 'Some College', 6: 'College Grad'
    }
    df['EduLabel'] = df['Education'].map(edu_labels)
    edu_cohort = df.groupby('EduLabel')['Diabetes_binary'].agg(['mean', 'count']).round(4)
    edu_cohort['mean'] = (edu_cohort['mean'] * 100).round(2)
    edu_cohort.columns = ['Diabetes Rate (%)', 'Sample Size']
    print(edu_cohort.to_string())

    return age_cohort, sex_cohort, income_cohort, edu_cohort

# ============================================================
# 4. STATISTICAL ANALYSIS
# ============================================================

def statistical_analysis(df):
    """Perform statistical tests to evaluate significance of findings."""
    print("\n" + "=" * 70)
    print("STATISTICAL ANALYSIS — HYPOTHESIS TESTING")
    print("=" * 70)

    # Chi-square test: Diabetes vs HighBP
    print("\n--- Chi-Square Test: Diabetes × High Blood Pressure ---")
    contingency_bpd = pd.crosstab(df['Diabetes_binary'], df['HighBP'])
    chi2, p, dof, expected = stats.chi2_contingency(contingency_bpd)
    print(f"Chi2 = {chi2:.4f}, p-value = {p:.6f}")
    print(f"Result: {'Significant' if p < 0.05 else 'Not Significant'} (α = 0.05)")

    # Chi-square test: Diabetes vs HighChol
    print("\n--- Chi-Square Test: Diabetes × High Cholesterol ---")
    contingency_chol = pd.crosstab(df['Diabetes_binary'], df['HighChol'])
    chi2_c, p_c, dof_c, _ = stats.chi2_contingency(contingency_chol)
    print(f"Chi2 = {chi2_c:.4f}, p-value = {p_c:.6f}")
    print(f"Result: {'Significant' if p_c < 0.05 else 'Not Significant'} (α = 0.05)")

    # T-test: BMI difference between diabetic and non-diabetic
    print("\n--- Independent T-Test: BMI (Diabetic vs Non-Diabetic) ---")
    bmi_diabetic = df[df['Diabetes_binary'] == 1]['BMI']
    bmi_nondiabetic = df[df['Diabetes_binary'] == 0]['BMI']
    t_stat, p_t = stats.ttest_ind(bmi_diabetic, bmi_nondiabetic, equal_var=False)
    print(f"Mean BMI (Diabetic): {bmi_diabetic.mean():.2f}")
    print(f"Mean BMI (Non-Diabetic): {bmi_nondiabetic.mean():.2f}")
    print(f"t-statistic = {t_stat:.4f}, p-value = {p_t:.6f}")
    print(f"Result: {'Significant' if p_t < 0.05 else 'Not Significant'} (α = 0.05)")

    # Chi-square test: Diabetes vs Sex
    print("\n--- Chi-Square Test: Diabetes × Sex ---")
    contingency_sex = pd.crosstab(df['Diabetes_binary'], df['Sex'])
    chi2_s, p_s, dof_s, _ = stats.chi2_contingency(contingency_sex)
    print(f"Chi2 = {chi2_s:.4f}, p-value = {p_s:.6f}")
    print(f"Result: {'Significant' if p_s < 0.05 else 'Not Significant'} (α = 0.05)")

    # Chi-square test: Diabetes vs Physical Activity
    print("\n--- Chi-Square Test: Diabetes × Physical Activity ---")
    contingency_pa = pd.crosstab(df['Diabetes_binary'], df['PhysActivity'])
    chi2_pa, p_pa, dof_pa, _ = stats.chi2_contingency(contingency_pa)
    print(f"Chi2 = {chi2_pa:.4f}, p-value = {p_pa:.6f}")
    print(f"Result: {'Significant' if p_pa < 0.05 else 'Not Significant'} (α = 0.05)")

    # Correlation analysis
    print("\n--- Correlation Analysis: Key Variables vs Diabetes ---")
    correlations = df[['Diabetes_binary', 'HighBP', 'HighChol', 'BMI', 'Smoker',
                      'HeartDiseaseorAttack', 'PhysActivity', 'GenHlth',
                      'MentHlth', 'PhysHlth', 'Age', 'Income', 'Education']].corr()['Diabetes_binary']
    print(correlations.sort_values(ascending=False).round(4).to_string())

    return correlations

# ============================================================
# 5. DATA VISUALIZATION
# ============================================================

def create_visualizations(df):
    """Generate publication-ready visualizations for the research paper."""
    sns.set_style("whitegrid")
    fig, axes = plt.subplots(2, 3, figsize=(18, 12))
    fig.suptitle('Digital Health Analytics — Patient Outcomes Research',
                 fontsize=16, fontweight='bold', y=0.98)

    # 1. Diabetes prevalence by age group
    age_labels = {1: '18-24', 2: '25-29', 3: '30-34', 4: '35-39', 5: '40-44',
                  6: '45-49', 7: '50-54', 8: '55-59', 9: '60-64', 10: '65-69',
                  11: '70-74', 12: '75-79', 13: '80+'}
    df['AgeGroup'] = df['Age'].map(age_labels)
    age_order = list(age_labels.values())
    age_diabetes = df.groupby('AgeGroup')['Diabetes_binary'].mean() * 100
    age_diabetes = age_diabetes.reindex(age_order)
    axes[0, 0].bar(range(len(age_diabetes)), age_diabetes.values, color='#006699', edgecolor='white')
    axes[0, 0].set_xticks(range(len(age_order)))
    axes[0, 0].set_xticklabels(age_order, rotation=45, ha='right', fontsize=7)
    axes[0, 0].set_title('Diabetes Prevalence by Age Group', fontsize=10, fontweight='bold')
    axes[0, 0].set_ylabel('Diabetes Rate (%)')
    axes[0, 0].set_xlabel('Age Group')

    # 2. BMI distribution: Diabetic vs Non-Diabetic
    bmi_diabetic = df[df['Diabetes_binary'] == 1]['BMI']
    bmi_nondiabetic = df[df['Diabetes_binary'] == 0]['BMI']
    axes[0, 1].hist(bmi_nondiabetic, bins=50, alpha=0.6, label='Non-Diabetic', color='green', density=True)
    axes[0, 1].hist(bmi_diabetic, bins=50, alpha=0.6, label='Diabetic', color='red', density=True)
    axes[0, 1].set_title('BMI Distribution by Diabetes Status', fontsize=10, fontweight='bold')
    axes[0, 1].set_xlabel('BMI')
    axes[0, 1].set_ylabel('Density')
    axes[0, 1].legend(fontsize=8)

    # 3. Diabetes by income level
    income_labels = {1: '<$10k', 2: '<$15k', 3: '<$20k', 4: '<$25k',
                     5: '<$35k', 6: '<$50k', 7: '<$75k', 8: '$75k+'}
    df['IncomeLabel'] = df['Income'].map(income_labels)
    inc_order = list(income_labels.values())
    inc_diabetes = df.groupby('IncomeLabel')['Diabetes_binary'].mean() * 100
    inc_diabetes = inc_diabetes.reindex(inc_order)
    axes[0, 2].bar(range(len(inc_diabetes)), inc_diabetes.values, color='#e74c3c', edgecolor='white')
    axes[0, 2].set_xticks(range(len(inc_order)))
    axes[0, 2].set_xticklabels(inc_order, rotation=45, ha='right', fontsize=7)
    axes[0, 2].set_title('Diabetes Prevalence by Income Level', fontsize=10, fontweight='bold')
    axes[0, 2].set_ylabel('Diabetes Rate (%)')
    axes[0, 2].set_xlabel('Income Level')

    # 4. Correlation heatmap
    corr_vars = ['Diabetes_binary', 'HighBP', 'HighChol', 'BMI', 'Smoker',
                 'HeartDiseaseorAttack', 'PhysActivity', 'GenHlth', 'Age']
    corr_matrix = df[corr_vars].corr()
    im = axes[1, 0].imshow(corr_matrix, cmap='coolwarm', vmin=-1, vmax=1, aspect='auto')
    axes[1, 0].set_xticks(range(len(corr_vars)))
    axes[1, 0].set_xticklabels(corr_vars, rotation=45, ha='right', fontsize=7)
    axes[1, 0].set_yticks(range(len(corr_vars)))
    axes[1, 0].set_yticklabels(corr_vars, fontsize=7)
    axes[1, 0].set_title('Correlation Heatmap', fontsize=10, fontweight='bold')
    fig.colorbar(im, ax=axes[1, 0], fraction=0.046)

    # 5. Diabetes by Sex
    sex_labels = {0: 'Female', 1: 'Male'}
    df['SexLabel'] = df['Sex'].map(sex_labels)
    sex_diabetes = df.groupby('SexLabel')['Diabetes_binary'].mean() * 100
    axes[1, 1].bar(sex_diabetes.index, sex_diabetes.values, color=['#3498db', '#e67e22'], edgecolor='white')
    axes[1, 1].set_title('Diabetes Prevalence by Sex', fontsize=10, fontweight='bold')
    axes[1, 1].set_ylabel('Diabetes Rate (%)')
    axes[1, 1].set_xlabel('Sex')

    # 6. General Health vs Diabetes
    genhlth_diabetes = df.groupby('GenHlth')['Diabetes_binary'].mean() * 100
    axes[1, 2].bar(genhlth_diabetes.index, genhlth_diabetes.values, color='#2ecc71', edgecolor='white')
    axes[1, 2].set_title('Diabetes Rate by General Health Rating', fontsize=10, fontweight='bold')
    axes[1, 2].set_ylabel('Diabetes Rate (%)')
    axes[1, 2].set_xlabel('General Health (1=Excellent, 5=Poor)')

    plt.tight_layout()
    plt.savefig('visualizations.png', dpi=200, bbox_inches='tight')
    print("Visualizations saved to 'visualizations.png'")
    plt.close()

    # Additional: Risk factor analysis
    fig2, ax = plt.subplots(figsize=(12, 6))
    risk_factors = ['HighBP', 'HighChol', 'Smoker', 'Stroke', 'HeartDiseaseorAttack',
                    'PhysActivity', 'Fruits', 'Veggies', 'DiffWalk', 'NoDocbcCost']
    risk_labels = ['High BP', 'High Cholesterol', 'Smoker', 'Stroke', 'Heart Disease',
                   'Physical Activity', 'Eats Fruits', 'Eats Veggies', 'Difficulty Walking', 'No Doc (Cost)']
    risk_rates = []
    for rf in risk_factors:
        rate = df[df[rf] == 1]['Diabetes_binary'].mean() * 100
        no_rate = df[df[rf] == 0]['Diabetes_binary'].mean() * 100
        risk_rates.append(rate - no_rate)

    colors = ['#e74c3c' if x > 0 else '#2ecc71' for x in risk_rates]
    ax.barh(range(len(risk_factors)), risk_rates, color=colors, edgecolor='white')
    ax.set_yticks(range(len(risk_factors)))
    ax.set_yticklabels(risk_labels, fontsize=9)
    ax.set_xlabel('Diabetes Rate Difference (With - Without Factor, %)')
    ax.set_title('Risk Factor Impact on Diabetes Prevalence', fontsize=12, fontweight='bold')
    ax.axvline(x=0, color='black', linewidth=0.8)
    plt.tight_layout()
    plt.savefig('risk_factors.png', dpi=200, bbox_inches='tight')
    print("Risk factor analysis saved to 'risk_factors.png'")
    plt.close()

# ============================================================
# 6. MAIN EXECUTION
# ============================================================

if __name__ == "__main__":
    df = load_data()
    diabetes_rate = exploratory_data_analysis(df)
    age_c, sex_c, inc_c, edu_c = cohort_analysis(df)
    correlations = statistical_analysis(df)
    create_visualizations(df)

    print("\n" + "=" * 70)
    print("ANALYSIS COMPLETE — See research_paper.md for full findings")
    print("=" * 70)
