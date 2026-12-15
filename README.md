# JEPA from Scratch in 10 Notebooks

Learn **Joint-Embedding Predictive Architectures (JEPA)** from first principles in 10 self-contained, runnable PyTorch notebooks.

Every notebook builds one core concept from scratch with zero external dataset downloads, runs on CPU (or MPS/CUDA) in seconds, and includes visual diagnostics, quantitative evaluations, and experiments to try.

## Curriculum

| # | Notebook | What You Build & Learn |
|---|---|---|
| 01 | [`01_why_jepa_generative_vs_embedding.ipynb`](notebooks/01_why_jepa_generative_vs_embedding.ipynb) | **Why JEPA?** Pixel-space MSE prediction vs. latent-space prediction over unpredictable stochastic backgrounds. |
| 02 | [`02_representation_collapse_and_ema.ipynb`](notebooks/02_representation_collapse_and_ema.ipynb) | **Collapse & EMA:** Trigger collapse on purpose, measure embedding std & effective rank, and fix it with Stop-Gradient + Predictor + EMA target encoders. |
| 03 | [`03_anti_collapse_vicreg_and_sigreg.ipynb`](notebooks/03_anti_collapse_vicreg_and_sigreg.ipynb) | **VICReg & SIGReg:** Prevent collapse without EMA by regularizing latent geometry (Variance-Invariance-Covariance and Sketched Isotropic Gaussian Regularization from LeJEPA/LeWorldModel). |
| 04 | [`04_energy_based_models_and_latent_variables.ipynb`](notebooks/04_energy_based_models_and_latent_variables.ipynb) | **Energy-Based Models & Latent-Variable JEPA:** Handle multimodal futures without averaging into impossible states, and see why limiting latent capacity $z$ sculpts sharp energy valleys. |
| 05 | [`05_patch_vit_and_block_masking.ipynb`](notebooks/05_patch_vit_and_block_masking.ipynb) | **Patch ViT & Multi-Block Masking:** Build 2D sinusoidal positional embeddings, visible-only ViT encoding, and I-JEPA's disjoint multi-block masks from scratch. |
| 06 | [`06_ijepa_from_scratch.ipynb`](notebooks/06_ijepa_from_scratch.ipynb) | **I-JEPA From Scratch:** Full Image JEPA (context ViT + EMA target ViT + masked ViT predictor) evaluated with frozen linear probes for color, shape, and position. |
| 07 | [`07_vjepa_temporal_video_prediction.ipynb`](notebooks/07_vjepa_temporal_video_prediction.ipynb) | **V-JEPA From Scratch:** Extend to video with 3D tubelet patching, 3D positional embeddings, future tubelet masking, and a frozen velocity probe. |
| 08 | [`08_action_conditioned_jepa_world_model.ipynb`](notebooks/08_action_conditioned_jepa_world_model.ipynb) | **Action-Conditioned World Model:** Train an interactive AC-JEPA / LeWorldModel with multi-step autoregressive rollout loss + SIGReg and evaluate 10-step open-loop imagination. |
| 09 | [`09_planning_in_latent_space_cem.ipynb`](notebooks/09_planning_in_latent_space_cem.ipynb) | **Planning in Latent Space:** Goal-directed receding-horizon MPC using **CEM** and **MPPI** entirely in JEPA latent space (no reward function, no pixel decoding). |
| 10 | [`10_world_model_surprise_and_hierarchical_jepa.ipynb`](notebooks/10_world_model_surprise_and_hierarchical_jepa.ipynb) | **Surprise & H-JEPA:** Use latent prediction error as a zero-label fault/anomaly detector (AUROC) and build a two-level Hierarchical JEPA ($\Delta t = 1$ vs. $\Delta t = 4$) to cut long-horizon drift. |

## Quickstart

### With `uv` (recommended)

```bash
uv venv
source .venv/bin/activate
uv pip install -e .
jupyter lab notebooks/
```

### With `pip`

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
jupyter lab notebooks/
```

## Verify All 10 Notebooks

Run every notebook headlessly end-to-end:

```bash
python scripts/run_all.py
# or with pytest:
pytest
```
