# Install radon using: pip install radon
import radon.metrics as radon_metrics
from radon.complexity import cc_rank

def calculate_cyclomatic_complexity(file_path):
    with open(file_path, 'r') as file:
        source_code = file.read()
    
    # Get the raw metrics
    raw_metrics = radon_metrics.analyze(source_code)
    print(f"Raw Metrics: {raw_metrics}")

    # Get CC ranks
    cc_ranks = cc_rank(source_code)
    
    # Convert cc ranks to integers before printing
    cc_ranks_int = {key: int(value) for key, value in cc_ranks.items()}
    print(f"CC Ranks: {cc_ranks_int}")

# Example usage
calculate_cyclomatic_complexity('main.py')
