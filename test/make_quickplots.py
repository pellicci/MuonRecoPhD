import ROOT

ROOT.gROOT.SetBatch(True)

input_filename = "skimmed_data_Triplemu.root"
root_file = ROOT.TFile(input_filename)
mytree = root_file.Get("Events")

nentries = mytree.GetEntriesFast()

muon1_4mom = ROOT.TLorentzVector()
muon2_4mom = ROOT.TLorentzVector()
muon3_4mom = ROOT.TLorentzVector()
muon4_4mom = ROOT.TLorentzVector()


h_mass  = ROOT.TH1F("h_mass","Dimuon invariant mass; m_{#mu#mu} [GeV]",100, 0., 120.)

h_mass_4l  = ROOT.TH1F("h_mass_4l","4-muon invariant mass; m_{#mu#mu} [GeV]",100, 70., 150.)

h_pt1   = ROOT.TH1F("h_pt1","Leading muon p_{T} [GeV]",100, 0, 120)
h_pt2   = ROOT.TH1F("h_pt2","Trailing muon p_{T} [GeV]",100, 0, 120)
h_eta1  = ROOT.TH1F("h_eta1","Leading muon p_{T} [GeV]",100, -2.5, 2.5)
h_eta2  = ROOT.TH1F("h_eta2","Trailing muon p_{T} [GeV]",100, -2.5, 2.5)
h_phi1  = ROOT.TH1F("h_phi1","Leading muon p_{T} [GeV]",100, -3.14, 3.14)
h_phi2  = ROOT.TH1F("h_phi2","Trailing muon p_{T} [GeV]",100, -3.14, 3.14)

h_dxy1 = ROOT.TH1F("h_dxy1","Leading muon d_xy [cm]",100, -0.06, 0.06)
h_dxy2 = ROOT.TH1F("h_dxy2","Trailing muon d_xy [cm]",100, -0.06, 0.06)
h_dz1  = ROOT.TH1F("h_dz1","Leading muon d_z [cm]",100, -0.06, 0.06)
h_dz2  = ROOT.TH1F("h_dz2","Trailing muon d_z [cm]",100, -0.06, 0.06)

h_pterr1 = ROOT.TH1F("h_pterr1","Leading muon p_{T} err [GeV]",100, 0, 5)
h_pterr2 = ROOT.TH1F("h_pterr2","Trailing muon p_{T} err [GeV]",100, 0, 5)

prof_pterr1 = ROOT.TProfile("prof_pterr1","Profile plot of pT err 1",50,0.,120.)
prof_pterr2 = ROOT.TProfile("prof_pterr2","Profile plot of pT err 2",50,0.,120.)

prof_ptrelerr1 = ROOT.TProfile("prof_ptrelerr1","Profile plot of relative pT err 1",50,0.,120.)
prof_ptrelerr2 = ROOT.TProfile("prof_ptrelerr2","Profile plot of relative pT err 2",50,0.,120.)

prof_ptrelerr_eta1 = ROOT.TProfile("prof_ptrelerr_eta1","Profile plot of pT err 1 vs eta",45,-2.5,2.5)
prof_ptrelerr_eta2 = ROOT.TProfile("prof_ptrelerr_eta2","Profile plot of pT err 2 vs eta",45,-2.5,2.5)

h_ip3d1 = ROOT.TH1F("h_ip3d1","Leading muon 3D IP [cm]",100, -0.01, 0.02) # 0.1)
h_ip3d2 = ROOT.TH1F("h_ip3d2","Trailing muon 3D IP [cm]",100, -0.01, 0.02) # 0.1)

h_sip3d1 = ROOT.TH1F("h_sip3d1","Leading muon 3D SIP ",100, -0.01, 5.)
h_sip3d2 = ROOT.TH1F("h_sip3d2","Trailing muon 3D SIP",100, -0.01, 5.)

h_nStation1  = ROOT.TH1F("h_nStation1","Leading muon number of stations ", 11, -0.5, 10.5)
h_nStation2  = ROOT.TH1F("h_nStation2","Trailing muon number of stations ", 11, -0.5, 10.5)
h_nTrkLayer1 = ROOT.TH1F("h_nTrkLayer1","Leading muon number of layers in traker ", 21, -0.5, 20.5)
h_nTrkLayer2 = ROOT.TH1F("h_nTrkLayer2","Trailing muon number of layers in tracker ", 21, -0.5, 20.5)

h_isGlobal1   = ROOT.TH1F("h_isGlobal1","Leading muon is global ", 2, -0.5, 1.5)
h_isGlobal2   = ROOT.TH1F("h_isGlobal2","Trailing muon is global ", 2, -0.5, 1.5)
h_isTracker1  = ROOT.TH1F("h_isTracker1","Leading muon is tracker mu ", 2, -0.5, 1.5)
h_isTracker2  = ROOT.TH1F("h_isTracker2","Trailing muon is tracker mu ", 2, -0.5, 1.5)
h_isStd1      = ROOT.TH1F("h_isStd1","Leading muon is standalone ", 2, -0.5, 1.5)
h_isStd2      = ROOT.TH1F("h_isStd2","Trailing muon is standalone ", 2, -0.5, 1.5)

h_isol1 = ROOT.TH1F("h_isol1","Leading muon isolation", 100, 0., 1.)
h_isol2 = ROOT.TH1F("h_isol2","Trailing muon isolation", 100, 0., 1.)

for jentry in range(nentries):
	ientry = mytree.LoadTree( jentry )
	if ientry < 0:
		break
	nb = mytree.GetEntry(jentry )
	if nb <= 0:
		continue

	if jentry % 10000 == 0:
	    print(">>> Processing event #",jentry)

	if mytree.nMuon < 4 :
		continue

	#if jentry > 100000 :
	#	break

	if(mytree.Muon_charge[0] * mytree.Muon_charge[1] > 0) :
		continue

	#if(mytree.Muon_charge[0] + mytree.Muon_charge[1] + mytree.Muon_charge[2] + mytree.Muon_charge[3] != 0) :
	#	continue
	#if not (mytree.Muon_tightId[0] and mytree.Muon_tightId[1] and mytree.Muon_tightId[2] and mytree.Muon_tightId[3]) :
	#	continue
	#if not (mytree.Muon_pfRelIso03_all[0] < 0.1 and mytree.Muon_pfRelIso03_all[1] < 0.1 and mytree.Muon_pfRelIso03_all[2] < 0.1 and mytree.Muon_pfRelIso03_all[3] < 0.1 ) :
	#	continue

	muon1_4mom.SetPtEtaPhiM(mytree.Muon_pt[0],mytree.Muon_eta[0],mytree.Muon_phi[0],0.115)
	muon2_4mom.SetPtEtaPhiM(mytree.Muon_pt[1],mytree.Muon_eta[1],mytree.Muon_phi[1],0.115)

	m12 = (muon1_4mom + muon2_4mom).M()	

	if mytree.nMuon > 3 :
		muon3_4mom.SetPtEtaPhiM(mytree.Muon_pt[2],mytree.Muon_eta[2],mytree.Muon_phi[2],0.115)
		muon4_4mom.SetPtEtaPhiM(mytree.Muon_pt[3],mytree.Muon_eta[3],mytree.Muon_phi[3],0.115)
		m_4l = (muon1_4mom + muon2_4mom + muon3_4mom + muon4_4mom).M()

	#if m12 < 85. or m12 > 95. :
	#	continue

	h_mass.Fill(m12)
	if mytree.nMuon > 3 :
		h_mass_4l.Fill(m_4l)

	h_pt1.Fill(muon1_4mom.Pt())
	h_pt2.Fill(muon2_4mom.Pt())
	h_eta1.Fill(muon1_4mom.Eta())
	h_eta2.Fill(muon2_4mom.Eta())
	h_phi1.Fill(muon1_4mom.Phi())
	h_phi2.Fill(muon2_4mom.Phi())

	h_dxy1.Fill(mytree.Muon_dxy[0])
	h_dxy2.Fill(mytree.Muon_dxy[1])

	h_dz1.Fill(mytree.Muon_dz[0])
	h_dz2.Fill(mytree.Muon_dz[1])

	h_pterr1.Fill(mytree.Muon_ptErr[0])
	h_pterr2.Fill(mytree.Muon_ptErr[1])

	prof_pterr1.Fill(muon1_4mom.Pt(),mytree.Muon_ptErr[0])
	prof_pterr2.Fill(muon2_4mom.Pt(),mytree.Muon_ptErr[1])
	prof_ptrelerr1.Fill(muon1_4mom.Pt(),mytree.Muon_ptErr[0]/muon1_4mom.Pt())
	prof_ptrelerr2.Fill(muon2_4mom.Pt(),mytree.Muon_ptErr[1]/muon2_4mom.Pt())
	prof_ptrelerr_eta1.Fill(muon1_4mom.Eta(),mytree.Muon_ptErr[0]/muon1_4mom.Pt())
	prof_ptrelerr_eta2.Fill(muon2_4mom.Eta(),mytree.Muon_ptErr[1]/muon2_4mom.Pt())

	h_ip3d1.Fill(mytree.Muon_ip3d[0])
	h_ip3d2.Fill(mytree.Muon_ip3d[1])
	h_sip3d1.Fill(mytree.Muon_sip3d[0])
	h_sip3d2.Fill(mytree.Muon_sip3d[1])

	h_nStation1.Fill(mytree.Muon_nStations[0])
	h_nStation2.Fill(mytree.Muon_nStations[1])
	h_nTrkLayer1.Fill(mytree.Muon_nTrackerLayers[0])
	h_nTrkLayer2.Fill(mytree.Muon_nTrackerLayers[1])

	h_isGlobal1.Fill(float(mytree.Muon_isGlobal[0]))
	h_isGlobal2.Fill(float(mytree.Muon_isGlobal[1]))
	h_isTracker1.Fill(float(mytree.Muon_isTracker[0]))
	h_isTracker2.Fill(float(mytree.Muon_isTracker[1]))
	h_isStd1.Fill(float(mytree.Muon_isStandalone[0]))
	h_isStd2.Fill(float(mytree.Muon_isStandalone[1]))

	h_isol1.Fill(mytree.Muon_pfRelIso03_all[0])
	h_isol2.Fill(mytree.Muon_pfRelIso03_all[1])

h_mass.SetLineWidth(2)


c0 = ROOT.TCanvas("c0", "Dimuon mass", 1200, 800)
h_mass.Draw("hist")
c0.SaveAs("plots/dimuon_mass.png")

c00 = ROOT.TCanvas("c00", "Dimuon mass", 1200, 800)
h_mass_4l.Draw("hist")
c00.SaveAs("plots/dimuon_mass_4l.png")

c1 = ROOT.TCanvas("c1", "Dimuon mass", 1200, 800)
c1.Divide(2,3)
c1.cd(1)
h_pt1.Draw("hist")
c1.cd(2)
h_pt2.Draw("hist")
c1.cd(3)
h_eta1.Draw("hist")
c1.cd(4)
h_eta2.Draw("hist")
c1.cd(5)
h_phi1.Draw("hist")
c1.cd(6)
h_phi2.Draw("hist")
c1.SaveAs("plots/dimuon_kinematics.png")

c2 = ROOT.TCanvas("c2", "Dimuon mass", 1200, 800)
c2.Divide(2,2)
c2.cd(1)
h_dxy1.Draw("hist")
c2.cd(2)
h_dxy2.Draw("hist")
c2.cd(3)
h_dz1.Draw("hist")
c2.cd(4)
h_dz2.Draw("hist")
c2.SaveAs("plots/dimuon_dist.png")

c3 = ROOT.TCanvas("c3", "Dimuon mass", 800, 800)
c3.Divide(1,2)
c3.cd(1)
h_pterr1.Draw("hist")
c3.cd(2)
h_pterr2.Draw("hist")
c3.SaveAs("plots/dimuon_pterr.png")

c31 = ROOT.TCanvas("c31", "Dimuon mass", 1200, 800)
c31.Divide(2,3)
c31.cd(1)
prof_pterr1.Draw()
c31.cd(2)
prof_pterr2.Draw()
c31.cd(3)
prof_ptrelerr1.Draw()
c31.cd(4)
prof_ptrelerr2.Draw()
c31.cd(5)
prof_ptrelerr_eta1.Draw()
c31.cd(6)
prof_ptrelerr_eta2.Draw()
c31.SaveAs("plots/dimuon_pterr_prof.png")

c4 = ROOT.TCanvas("c4", "Dimuon mass", 1200, 800)
c4.Divide(2,2)
c4.cd(1)
ROOT.gPad.SetLogy()
h_ip3d1.Draw("hist")
c4.cd(2)
ROOT.gPad.SetLogy()
h_ip3d2.Draw("hist")
c4.cd(3)
ROOT.gPad.SetLogy()
h_sip3d1.Draw("hist")
c4.cd(4)
ROOT.gPad.SetLogy()
h_sip3d2.Draw("hist")
c4.SaveAs("plots/dimuon_ip3d.png")

c5 = ROOT.TCanvas("c5", "", 1200, 800)
c5.Divide(2,2)
c5.cd(1)
h_nStation1.Draw("hist")
c5.cd(2)
h_nStation2.Draw("hist")
c5.cd(3)
h_nTrkLayer1.Draw("hist")
c5.cd(4)
h_nTrkLayer2.Draw("hist")
c5.SaveAs("plots/dimuon_nHits.png")

c6 = ROOT.TCanvas("c6", "", 1200, 800)
c6.Divide(2,3)
c6.cd(1)
h_isGlobal1.Draw("hist")
c6.cd(2)
h_isGlobal2.Draw("hist")
c6.cd(3)
h_isTracker1.Draw("hist")
c6.cd(4)
h_isTracker2.Draw("hist")
c6.cd(5)
h_isStd1.Draw("hist")
c6.cd(6)
h_isStd2.Draw("hist")
c6.SaveAs("plots/dimuon_isMuon.png")

c7 = ROOT.TCanvas("c7", "", 1200, 800)
c7.Divide(1,2)
c7.cd(1)
h_isol1.Draw("hist")
c7.cd(2)
h_isol2.Draw("hist")
c7.SaveAs("plots/dimuon_isolation.png")
