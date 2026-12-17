"""Tests comportementaux du modèle (Lab 3), à la manière de CheckList (Ribeiro et al., 2020).

On teste ce que fait le modèle, pas seulement sa métrique globale :
- performance minimale (MFT) : métrique primaire au seuil de dataset.yaml, coût métier
  inférieur à celui des politiques naïves, performance par sous-groupe sensible ;
- invariance (INV) : changer un attribut sans effet attendu ne change pas la décision ;
- directionnels (DIR) : augmenter une variable ne déplace le risque que dans le bon sens.
Modèle testé : models/model (dvc repro, ou step train du pipeline), sur data/processed/test.csv,
au seuil de décision du modèle. Les attentes propres au dataset sont dans tests/behavior.yaml.
Sans modèle local (CI du Lab 6), les tests sont ignorés.
"""

from pathlib import Path

import numpy as np
import pandas as pd
import pytest
import yaml

from src.dataset_config import load_config
from src.train import MODEL_DIR, TEST_CSV, compute_metrics

CFG = load_config()
EXPECT = yaml.safe_load(Path(__file__).with_name("behavior.yaml").read_text(encoding="utf-8"))
