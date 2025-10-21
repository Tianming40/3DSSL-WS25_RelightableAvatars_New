# 3DSSL-WS25_RelightableAvatars
Project for creating relightable head avatars, based on SurFhead and Neural Gaffer.

## Project Goals
1. Run and understand SurFhead avatars.
2. Run Neural Gaffer to generate relit videos.
3. Extend SurFhead with BRDF decomposition.
4. Train a relightable SurFhead model.
5. Compare against a pipeline of SurFhead -> Neural Gaffer.

## Team Members
+ Tianming Zhang
+ Arda Sabanci


## Project Structure
- `code/`: All source code, organized by project milestones.
  - for `surfhead_baseline` project, probably need to check the cuda path:
```
export CUDA_HOME=$CONDA_PREFIX
export PATH=$CUDA_HOME/bin:$PATH
export LD_LIBRARY_PATH=$CUDA_HOME/lib64:$LD_LIBRARY_PATH

pip install torch==2.0.1+cu117 torchvision==0.15.2+cu117 torchaudio==2.0.2 --extra-index-url https://download.pytorch.org/whl/cu117

python -c "import torch; print(torch.version.cuda); print(torch.cuda.is_available())"

pip install -r requirements.txt

```
- `data/`: Datasets and trained models (large files are not version-controlled).
- `experiments/`: Experiment configurations, logs, and results.
- `docs/`: Project documentation, meeting notes, and relevant papers.


