import ROOT                                     # pyright: ignore[reportMissingImports]
from ROOT import TH1F, TH2F                     # pyright: ignore[reportMissingImports]
from pathlib import Path



INPUT_DIR = Path("Output_Root")
MC_FILE = INPUT_DIR / "eID_MC_hists.root"

OUTPUT_DIR = Path("Plots")


def plot_comparison(signal_dir: ROOT.TDirectory, background_dir: ROOT.TDirectory, variable: str) -> None:

    # global stuff
    label_x_dict = {
        "pT_hist": "$p_T$ [GeV/c]",
        "EoverP_hist": "$\frac{E_{cluster}}{p_{track}}$",
        "normalized_electron_likelihood_hist": "Normalized Electron Likelihood",
        "isolation_energy_ratio_hist": "Isolation Energy Ratio",
        "p_eDIS_hist": "eDIS Probability",
        "p_eDIS_signal_hist": "eDIS Signal Probability",
        "p_eDIS_background_hist": "eDIS Background Probability"
    }

    # Retrieve histograms
    h_signal = signal_dir.Get(variable)
    h_background = background_dir.Get(variable)

    if not h_signal or not h_background:
        print(f"Warning: Could not find {variable}")
        return

    # Create canvas
    canvas = ROOT.TCanvas(f"canvas_{variable}", variable, 900, 700)

    # Style histograms
    h_signal.SetLineColor(ROOT.kBlue)
    h_signal.SetLineWidth(2)
    h_signal.SetFillColorAlpha(ROOT.kBlue, 0.35)

    h_background.SetLineColor(ROOT.kRed)
    h_background.SetLineWidth(2)
    h_background.SetFillColorAlpha(ROOT.kRed, 0.35)

    # Axis titles
    h_signal.SetTitle("")
    h_signal.GetXaxis().SetTitle(label_x_dict.get(variable))
    h_signal.GetYaxis().SetTitle("Normalized Counts")

    # Draw histograms
    h_signal.Draw("HIST")
    h_background.Draw("HIST SAME")

    # Legend
    legend = ROOT.TLegend(0.65, 0.75, 0.88, 0.88)
    legend.SetBorderSize(0)
    legend.SetFillStyle(0)
    legend.AddEntry(h_signal, "Signal", "l")
    legend.AddEntry(h_background, "Background", "l")
    legend.Draw()


    # Save plot as high-resolution PNG
    canvas.SetHighLightColor(2)
    canvas.SaveAs(str(OUTPUT_DIR / f"{variable}.png"))

    canvas.Draw()


def main() -> None:

    # Open ROOT file
    infile = ROOT.TFile.Open(str(MC_FILE), "READ")

    # Retrieve histogram directories
    signal_dir = infile.Get("Signal/PDFs")
    background_dir = infile.Get("Background/PDFs")

    # Plot selected variables
    variables = [
        "pT_hist",
        "EoverP_hist",
        "normalized_electron_likelihood_hist",
        "isolation_energy_ratio_hist",
    ]

    for variable in variables:
        plot_comparison(signal_dir, background_dir, variable)

    infile.Close()


if __name__ == "__main__":
    main()

