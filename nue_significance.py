import cabinetry
import argparse
import matplotlib.pyplot as plt

parser = argparse.ArgumentParser("SND nue significance calculator")
parser.add_argument("cabinetry_config")

opts = parser.parse_args()

cabinetry.set_logging()

# Get config
config = cabinetry.configuration.load(opts.cabinetry_config)
cabinetry.configuration.print_overview(config)

# Build templates and make histogram figure
cabinetry.templates.build(config, method="uproot")
cabinetry.templates.postprocess(config)
histogram = cabinetry.visualize.data_mc_from_histograms(config)

# Build workspace and save
workspace_path = "cabinetry_workspace.json"
spec = cabinetry.workspace.build(config)
cabinetry.workspace.save(spec, workspace_path)

# Model Structure Visulation
model, data = cabinetry.model_utils.model_and_data(spec, asimov=True)
cabinetry.visualize.modifier_grid(model)

# Model fitting results (expected pereformance with Asimov data)
fit_results = cabinetry.fit.fit(model, data)
cabinetry.visualize.pulls(fit_results, exclude=["Signal_norm"])
cabinetry.visualize.correlation_matrix(fit_results)

# Calculate, visualise the templatesd and tabulate yields
model_pred = cabinetry.model_utils.prediction(model)
cabinetry.visualize.data_mc(model_pred, data, config=config, figure_folder = "figures_asimov")
yield_table = cabinetry.tabulate.yields(model_pred, data)

# Ranking Nuisance Parameters
ranking_results = cabinetry.fit.ranking(model, data)
cabinetry.visualize.ranking(ranking_results, figure_folder="figures_asimov")

# Get Asimov dataset
asimov_data = cabinetry.model_utils.asimov_data(model)

# Histograms from workspace
cabinetry.visualize.data_mc(model_pred, asimov_data, config=config, figure_folder = "figures_asimov")

# Calculate Significance
significance_results = cabinetry.fit.significance(model, asimov_data)

print("Significance Results:", significance_results)

cabinetry.visualize.templates(config)
