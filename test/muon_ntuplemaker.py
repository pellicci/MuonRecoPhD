import ROOT
import sys
import glob

from PhysicsTools.NanoAODTools.postprocessing.framework.postprocessor import PostProcessor
from PhysicsTools.NanoAODTools.postprocessing.framework.datamodel import Collection 
from PhysicsTools.NanoAODTools.postprocessing.framework.datamodel import Object
from PhysicsTools.NanoAODTools.postprocessing.framework.eventloop import Module

filelists = sorted(glob.glob("filelists/List_2016.txt"))
print filelists
def read_filelist(txtfile):
    files = []
    with open(txtfile) as f:
        for line in f:
            line = line.strip()
            if not line:
                continue
            if line.startswith("#"):
                continue
            files.append(line)
    return files

json_file = "cert_2016.json"

class MuonDumper:
    def beginJob(self): pass
    def endJob(self): pass
    def beginFile(self, inputFile, outputFile, inputTree, wrappedOutputTree):
        self.out = wrappedOutputTree
    def endFile(self, inputFile, outputFile, inputTree, wrappedOutputTree):
        outputFile.cd()
        pass

    def analyze(self, event):

        HLT = Object(event, "HLT")
        muons = Collection(event, "Muon")

        #if not (HLT.Mu20_Mu10): 
        #    return False

        if not (HLT.TripleMu_12_10_5): 
            return False

        return True

for flist in filelists:

    files = read_filelist(flist)

    p = PostProcessor(
        outputDir=".",
        inputFiles=files,
        cut=None,
        branchsel="keep_and_drop.txt",
        modules=[MuonDumper()],
        jsonInput=json_file,
        noOut=False
    )

    p.run()