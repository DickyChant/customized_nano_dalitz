"""Sherpa NLO diphoton samples with on-the-fly scale/PDF variations, for the CMSSW_15_0_X
customized NanoAOD with the generator-weight fixes (nano_cff.customizeGenWeights).

All entries are release="15_0" (Run2 UL via the run2_nanoAOD_106Xv2 twins, Run3 natively);
submit with --slim, which the Run2 _15X twins require:
    python crab_submit.py --samples samples_sherpa_nlo --release 15_0 --slim

Weights: 4 Sherpa bookkeeping weights + 7-point scale + NNPDF31_nnlo_as_0118_mc_hessian_pdfas
(103 members, member 0 repeating the central scale point) + NNPDF30_nnlo_as_0118_hessian central
= 115 named weights. With customizeGenWeights (all w_i / w_nominal):
  LHEScaleWeight (9): [0] MUR0.5 MUF0.5, [1] 0.5 1, [2] 0.5 2 (not run, 1.0), [3] 1 0.5, [4] 1 1,
                      [5] 1 2, [6] 2 0.5 (not run, 1.0), [7] 2 1, [8] 2 2; all with PDF325300
  LHEPdfWeight (103): PDF325300..325402 ([0] member 0, [1..100] Hessian, [101]/[102] alpha_s 0.116/0.120)
  PSWeight (1): dummy 1.0 (Sherpa has no separate shower weights)
The bookkeeping weights and the NNPDF30 central are not stored (keepAllPSWeights=True puts all 114
non-nominal weights in PSWeight instead).

130X MiniAOD needs the run3_nanoAOD_pre142X modifier under 15_0 (else jetPuppiTable throws
UnknownUserFloat pileupJetIdPuppi:fullDiscriminant).
Disk/tape status from DAS on 2026-12-08; tape-only datasets need a CRAB tape recall.
"""

_C = "PhysicsTools/NanoDalitz/nano_cff."
_GENW = "," + _C + "customizeGenWeights"

SAMPLES = [
    # ---- Run2 UL: DiPhoton2Jets_13TeV-sherpa (SMP-RunIISummer20UL18GEN-00048 setup) ----
    dict(name="DiPhoton2Jets_sherpa_UL16APV_15X", release="15_0", isData=False,  # 869 files, 38.4M evt, disk
         dataset="/DiPhoton2Jets_13TeV-sherpa/RunIISummer20UL16MiniAODAPVv2-106X_mcRun2_asymptotic_preVFP_v11-v2/MINIAODSIM",
         era="Run2_2016_HIPM,run2_nanoAOD_106Xv2", globaltag="106X_mcRun2_asymptotic_preVFP_v11",
         customise=_C + "customizeAllMergedElectron2016APV" + _GENW),
    dict(name="DiPhoton2Jets_sherpa_UL16_15X", release="15_0", isData=False,  # 1012 files, 43.7M evt, tape
         dataset="/DiPhoton2Jets_13TeV-sherpa/RunIISummer20UL16MiniAODv2-106X_mcRun2_asymptotic_v17-v2/MINIAODSIM",
         era="Run2_2016,run2_nanoAOD_106Xv2", globaltag="106X_mcRun2_asymptotic_v17",
         customise=_C + "customizeAllMergedElectron2016" + _GENW),
    dict(name="DiPhoton2Jets_sherpa_UL17_15X", release="15_0", isData=False,  # 2379 files, 97.7M evt, tape
         dataset="/DiPhoton2Jets_13TeV-sherpa/RunIISummer20UL17MiniAODv2-106X_mc2017_realistic_v9-v2/MINIAODSIM",
         era="Run2_2017,run2_nanoAOD_106Xv2", globaltag="106X_mc2017_realistic_v9",
         customise=_C + "customizeAllMergedElectron2017" + _GENW),
    dict(name="DiPhoton2Jets_sherpa_UL18_15X", release="15_0", isData=False,  # 3118 files, 145.4M evt, tape
         dataset="/DiPhoton2Jets_13TeV-sherpa/RunIISummer20UL18MiniAODv2-106X_upgrade2018_realistic_v16_L1v1-v2/MINIAODSIM",
         era="Run2_2018,run2_nanoAOD_106Xv2", globaltag="106X_upgrade2018_realistic_v16_L1v1",
         customise=_C + "customizeAllMergedElectron2018" + _GENW),

    # ---- Run3: DiPhoton2Jets_13p6TeV-sherpa (HDalitz ID only) ----
    dict(name="DiPhoton2Jets_sherpa_Run3Summer22", release="15_0", isData=False,  # 763 files, 24.9M evt, tape
         dataset="/DiPhoton2Jets_13p6TeV-sherpa/Run3Summer22MiniAODv4-130X_mcRun3_2022_realistic_v5-v3/MINIAODSIM",
         era="Run3,run3_nanoAOD_pre142X", globaltag="130X_mcRun3_2022_realistic_v5",
         customise=_C + "customizeHDalitzMergedElectron" + _GENW),
    dict(name="DiPhoton2Jets_sherpa_Run3Summer22EE", release="15_0", isData=False,  # 1663 files, 68.3M evt, tape
         dataset="/DiPhoton2Jets_13p6TeV-sherpa/Run3Summer22EEMiniAODv4-130X_mcRun3_2022_realistic_postEE_v6-v3/MINIAODSIM",
         era="Run3,run3_nanoAOD_pre142X", globaltag="130X_mcRun3_2022_realistic_postEE_v6",
         customise=_C + "customizeHDalitzMergedElectron" + _GENW),
    dict(name="DiPhoton2Jets_sherpa_Run3Summer23", release="15_0", isData=False,  # 1513 files, 44.4M evt, disk
         dataset="/DiPhoton2Jets_13p6TeV-sherpa/Run3Summer23MiniAODv4-130X_mcRun3_2023_realistic_v15-v2/MINIAODSIM",
         era="Run3_2023,run3_nanoAOD_pre142X", globaltag="130X_mcRun3_2023_realistic_v15",
         customise=_C + "customizeHDalitzMergedElectron" + _GENW),
    dict(name="DiPhoton2Jets_sherpa_Run3Summer23BPix", release="15_0", isData=False,  # 919 files, 24.4M evt, disk
         dataset="/DiPhoton2Jets_13p6TeV-sherpa/Run3Summer23BPixMiniAODv4-130X_mcRun3_2023_realistic_postBPix_v6-v2/MINIAODSIM",
         era="Run3_2023,run3_nanoAOD_pre142X", globaltag="130X_mcRun3_2023_realistic_postBPix_v6",
         customise=_C + "customizeHDalitzMergedElectron" + _GENW),

    # ---- Run3 2024: GG-3Jets-1NLO2LO (SMP-RunIII2024Summer24GS-00004), native 15_0 MiniAODv6 ----
    dict(name="GG3Jets1NLO2LO_sherpa_RunIII2024Summer24", release="15_0", isData=False,  # 9343 files, 244.5M evt, disk
         dataset="/GG-3Jets-1NLO2LO_TuneSherpaDef_13p6TeV_sherpaMEPS/RunIII2024Summer24MiniAODv6-150X_mcRun3_2024_realistic_v2-v2/MINIAODSIM",
         era="Run3_2024", globaltag="150X_mcRun3_2024_realistic_v2",
         customise=_C + "customizeHDalitzMergedElectron" + _GENW),
]
