import ROOT                                     # pyright: ignore[reportMissingImports]
from ROOT import TH1F, TH2F                     # pyright: ignore[reportMissingImports]
from pathlib import Path



INPUT_DIR = Path("Output_Root")
MC_FILE = INPUT_DIR / "eID_MC_hists.root"
REC_FILE = INPUT_DIR / "eID_Rec_hists.root"

OUTPUT_DIR = Path("Plots")


def plot_comparison(signal_dir: ROOT.TDirectory, background_dir: ROOT.TDirectory, variable: str) -> None:

    # global stuff
    label_x_dict = {
        "pT_hist": "p_{T} [GeV/c]",
        "EoverP_hist": "E_{cluster} / p_{track}",
        "normalized_electron_likelihood_hist": "L_{e} / (L_{e} + L_{#pi} + L_{K} + L_{p})",
        "isolation_energy_ratio_hist": "E_{cluster} / #sum E_{clusters}^{#delta R < 0.8}",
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
    h_signal.GetXaxis().SetTitle(label_x_dict.get(variable, variable))
    h_signal.GetYaxis().SetTitle("Normalized Counts")

    h_signal.GetXaxis().SetLabelSize(0.03)
    h_signal.GetYaxis().SetLabelSize(0.03)

    # Draw histograms
    h_signal.Draw("HIST")
    h_background.Draw("HIST SAME")
    
    max_y = max(h_signal.GetMaximum(), h_background.GetMaximum())
    h_signal.SetMaximum(max_y * 1.1)  # Add some padding to the top

    if variable in ["normalized_electron_likelihood_hist",
                "isolation_energy_ratio_hist"]:
        canvas.SetLogy()
        if variable == "normalized_electron_likelihood_hist":
            h_signal.SetMinimum(1e-2)  # Set a minimum for log scale to avoid issues with zero counts
        elif variable == "isolation_energy_ratio_hist":
            h_signal.SetMinimum(1e-3)  # Set a minimum for log scale to avoid issues with zero counts
        h_signal.GetXaxis().SetRangeUser(0, 1)  # Set x-axis range for these variables

    # Legend
    legend = ROOT.TLegend(0.65, 0.75, 0.88, 0.88)
    legend.SetBorderSize(0)
    legend.SetFillStyle(0)
    legend.AddEntry(h_signal, "Signal")
    legend.AddEntry(h_background, "Background")
    legend.SetTextSize(0.04)
    legend.Draw()


    # Save plot as high-resolution PNG
    canvas.SetHighLightColor(2)
    canvas.SaveAs(str(OUTPUT_DIR / "PNG" / f"{variable}.png"))
    canvas.SaveAs(str(OUTPUT_DIR / "PDF" / f"{variable}.pdf"))

    canvas.Draw()





def plot_signal_prob(rec_file) -> None:

    # Retrieve histograms
    h_signal = rec_file.Get("p_eDIS_signal_hist")
    h_background = rec_file.Get("p_eDIS_background_hist")
    h_all = rec_file.Get("p_eDIS_hist")

    # Normalize histograms
    h_signal.Scale(1.0 / h_signal.Integral())
    h_background.Scale(1.0 / h_background.Integral())
    h_all.Scale(1.0 / h_all.Integral())


    # Create canvas
    canvas = ROOT.TCanvas(f"canvas", "Signal Probability", 900, 700)

    # Style histograms
    h_signal.SetLineColor(ROOT.kBlue)
    h_signal.SetLineWidth(2)
    h_signal.SetFillColorAlpha(ROOT.kBlue, 0.35)

    h_background.SetLineColor(ROOT.kRed)
    h_background.SetLineWidth(2)
    h_background.SetFillColorAlpha(ROOT.kRed, 0.35)

    # Axis titles
    h_signal.SetTitle("")
    h_signal.GetXaxis().SetTitle("p_{eDIS}")
    h_signal.GetYaxis().SetTitle("Normalized Counts")

    h_signal.GetXaxis().SetLabelSize(0.03)
    h_signal.GetYaxis().SetLabelSize(0.03)

    # Draw histograms
    h_signal.Draw("HIST")
    h_background.Draw("HIST SAME")
    
    max_y = max(h_signal.GetMaximum(), h_background.GetMaximum())
    h_signal.SetMaximum(max_y * 1.1)  # Add some padding to the top
    h_signal.GetXaxis().SetRangeUser(0, 1)
    canvas.SetLogy()
    h_signal.SetMinimum(1e-4)  # Set a minimum for log scale to avoid issues with zero counts

    # Legend
    legend = ROOT.TLegend(0.65, 0.75, 0.88, 0.88)
    legend.SetBorderSize(0)
    legend.SetFillStyle(0)
    legend.AddEntry(h_signal, "Signal")
    legend.AddEntry(h_background, "Background")
    legend.SetTextSize(0.04)
    legend.Draw()


    # Save plot as high-resolution PNG
    canvas.SetHighLightColor(2)
    canvas.SaveAs(str(OUTPUT_DIR / "PNG" / f"p_eDIS_hist.png"))
    canvas.SaveAs(str(OUTPUT_DIR / "PDF" / f"p_eDIS_hist.pdf"))

    canvas.Draw()




def main() -> None:

    if not OUTPUT_DIR.exists():
        OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
        (OUTPUT_DIR / "PNG").mkdir(parents=True, exist_ok=True)
        (OUTPUT_DIR / "PDF").mkdir(parents=True, exist_ok=True)

     # Global ROOT style
    ROOT.gStyle.SetOptStat(0)
    ROOT.gStyle.SetTitleFont(42, "XYZ")
    ROOT.gStyle.SetLabelFont(42, "XYZ")
    ROOT.gStyle.SetTitleSize(0.04, "XYZ")

    # Open ROOT file
    infile_MC = ROOT.TFile.Open(str(MC_FILE), "READ")
    infile_REC = ROOT.TFile.Open(str(REC_FILE), "READ")

    # Retrieve histogram directories
    signal_dir = infile_MC.Get("Signal/PDFs")
    background_dir = infile_MC.Get("Background/PDFs")

    # Plot selected variables
    variables = [
        "pT_hist",
        "EoverP_hist",
        "normalized_electron_likelihood_hist",
        "isolation_energy_ratio_hist",
    ]

    for variable in variables:
        plot_comparison(signal_dir, background_dir, variable)

    # Plot signal probability
    plot_signal_prob(infile_REC)

    infile_MC.Close()
    infile_REC.Close()


if __name__ == "__main__":
    main()

