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
    - under `surfhead` env build
      ```
      mkdir -p $CONDA_PREFIX/etc/conda/activate.d
      nano $CONDA_PREFIX/etc/conda/activate.d/env_vars.sh
    
      ```
      then take
      ```aiignore
      #!/bin/bash
      export CUDA_HOME=$CONDA_PREFIX
      export PATH=$CUDA_HOME/bin:$PATH
      export LD_LIBRARY_PATH=$CUDA_HOME/lib64:$LD_LIBRARY_PATH
    
      ```
      then
      `chmod +x $CONDA_PREFIX/etc/conda/activate.d/env_vars.sh
      `





- `data/`: Datasets and trained models (large files are not version-controlled).
- `experiments/`: Experiment configurations, logs, and results.
- `docs/`: Project documentation, meeting notes, and relevant papers.
test from Tianming
test from lab laptop
