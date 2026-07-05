from utils.loader import load_data
from analyzer import analyze_domains

data = load_data("../data/websites.csv")

analyze_domains(data)