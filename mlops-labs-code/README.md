# Code des labs MLOps (extrait des énoncés PDF)

Chaque dossier `labX-…` reproduit l'arborescence à copier **à la racine de votre fork**
`~/mlops-cours-2026` (le repo du cours : https://github.com/firaskhl/mlops-cours-2026).
Tous les fichiers ont été extraits des énoncés (Python vérifié par `ast.parse`, YAML par `yaml.safe_load`).
Relisez-les avant de les lancer : l'extraction depuis un PDF n'est pas infaillible.

Prérequis : Labs 0, 1, 2 et 5 faits (leurs énoncés ne sont pas dans cette archive).

## Méthode pour chaque lab
```bash
cd ~/mlops-cours-2026
set -a && source .env && set +a && make pf
git switch main && git pull && git switch -c lab/mX-nom
cp -r /chemin/vers/labX-…/* .        # copier les fichiers du lab
# puis suivre l'énoncé étape par étape (commandes, tests, sorties attendues)
make check-mX                        # doit être entièrement vert
git add <fichiers> && git commit -m "Lab X: ..." && git push -u origin lab/mX-nom
# ouvrir la pull request, faire relire par le partenaire, fusionner
```
Ne commitez jamais `.env`, `.dvc/config.local`, ni les `.pkl` de la démo ModelScan.

## Lab 0 — branche lab/m0-setup
`labs/m0-setup/smoke_mlflow.py` + `infra/` et `.env.example` (déjà dans le repo du cours, fournis pour lecture).
`make prefetch && make cluster && make preload && make storage && make mlflow && make pf && make check-m0`

## Lab 3 — branche lab/m3-validation (étapes 1 à 7)
| Fichier | Étape |
|---|---|
| src/validate_data.py, src/simulate.py | 1 (suite GE, données corrompues) |
| pipelines/requirements.txt, Dockerfile(+.dockerignore) | 2.3 (image 1.1.0) |
| pipelines/scoring_pipeline.py | 3 et 6.3 (gates dans le pipeline) |
| pipelines/test_bad_data.py | 4.2 (échec forcé) |
| src/detect_drift.py, pipelines/drift_demo.py | 5 (KS + PSI) |
| tests/behavior.yaml, tests/test_model_behavior.py, src/validate_model.py | 6 (Evidently, image 1.2.0) |
Vérification : `make check-m3`.

## Lab 4 — branche lab/m4-packaging (étapes 1 à 9)
```bash
uv run python packaging/app/export_onnx.py
uv run python packaging/app/verify_onnx.py
uv run python packaging/sample_request.py > /tmp/request.json
uv run python -m uvicorn app.serve:app --app-dir packaging --port 8000 &   # tester puis: kill %1
docker build -f packaging/Dockerfile.naive -t scoring-api:naive .
MODEL_VERSION=$(uv run python -c "import json; print(json.load(open('packaging/model/metadata.json'))['model_version'])")
docker build -f packaging/Dockerfile -t scoring-api:optimized --build-arg VERSION=1.0.0 --build-arg MODEL_VERSION="$MODEL_VERSION" .
uv run python packaging/app/benchmark.py
uv run python packaging/bento/save_model.py && (cd packaging/bento && uv run bentoml build)
uv run bentoml containerize scoring_bento:latest -t scoring-api:bentoml
# Trivy / ModelScan : voir étape 7 de l'énoncé
docker tag scoring-api:optimized localhost:5001/scoring-api:1.0.0 && docker push localhost:5001/scoring-api:1.0.0
cp labs/m4-packaging/starter/rapport-m4.md reports/rapport-m4.md   # à rédiger avec VOS chiffres
make check-m4
```
Ne créez JAMAIS `packaging/__init__.py`. Ne poussez jamais l'image `naive` (elle contient votre `.env`).
Livrables à rédiger vous-même : `reports/rapport-m4.md` et `reports/mission-m4.md` (image -20 %).

## Lab 6 — branches lab/m6-cicd, lab/m6-argocd, lab/m6-ct, lab/m6-rapport
| Fichier | Étape |
|---|---|
| tests/conftest.py, tests/test_serve.py | 1.2 |
| k8s/base/*, k8s/overlays/staging|prod/*, tests/test_k8s.py | 1.3 |
| .github/workflows/ci.yml | 2.1 |
| k8s/argocd-app.yaml | 4.2 |
| pipelines/trigger_ct.py | 6.3 |
| pipelines/ct_pipeline.py, tests/test_ct.py | 7 |
Vérification : `make check-m6`. Mission autonome : `reports/mission-m6.md`.
