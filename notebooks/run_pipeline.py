import pandas as pd
import numpy as np

def run_pipeline():
    """Main pipeline to run Mutual Fund Analytics"""

    print("Starting pipeline...")

    # Load data
    nav = pd.read_csv("data/raw/02_nav_history.csv")
    portfolio = pd.read_csv("data/raw/09_portfolio_holdings.csv")
    scheme = pd.read_csv("data/processed/07_scheme_performance.csv")
    inv = pd.read_csv("data/processed/08_investor_transactions.csv")

    print("Data loaded successfully")

    portfolio.columns = portfolio.columns.str.strip().str.lower().str.replace(" ", "_")

    print("Data cleaned")
    print("Pipeline completed successfully!")

if __name__ == "__main__":
    run_pipeline()