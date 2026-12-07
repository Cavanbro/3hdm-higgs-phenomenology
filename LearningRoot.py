import ROOT
import sys

if len(sys.argv) != 3:
    print(f"USAGE: {sys.argv[0]} <input file> <output file>")
    sys.exit(1)
inFileName = sys.argv[1]
outFileName = sys.argv[2]

print("reading from", inFileName, "and writing to", outFileName)

inFile = ROOT.TFile.Open(inFileName, "READ")
if not inFile or inFile.isZombie():
    raise OSError(f"Could not open {inFileName}")

tree = inFile.Get("HASCO")
if not tree:
    raise ValueError("Could not find the HASCO tree")

mll = ROOT.TH1D("data", "m_{ll}, data", 150, 50e3, 200e3)
mll.Sumw2() # <- track "sum of squared weights for bin uncertainties?"

for entryNum in range(tree.GetEntries()):
    tree.GetEntry(entryNum)
    if getattr(tree, "lep_n") != 2:
        continue
    lepton0 = ROOT.TLorentzVector()
    lepton1 = ROOT.TLorentzVector()

    pt = getattr(tree, "lep_pt")
    eta = getattr(tree, "lep_eta")
    phi = getattr(tree, "lep_phi")
    nrg = getattr(tree, "lep_E")
    lepton0.SetPtEtaPhiE(pt[0], eta[0], phi[0], nrg[0])
    lepton1.SetPtEtaPhiE(pt[1], eta[1], phi[1], nrg[1])
    dilepton = lepton0 + lepton1
    dileptonMass = dilepton.M() # Get invariant mass of two lepton system 

    mll.Fill(dileptonMass)

mll.SetDirectory(0)
inFile.Close()
outHistFile = ROOT.TFile.Open(outFileName, "RECREATE")
if not outHistFile or outHistFile.IsZombie():
    raise OSError(f"Could not create {outFileName}")
outHistFile.cd()
