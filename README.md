# COOPERNAUT - Cooperative Autonomous Driving

This repository contains the implementation of **COOPERNAUT: End-to-End Driving with Cooperative Perception for Networked Vehicles** (CVPR 2022).

## Overview

COOPERNAUT is an end-to-end learning model that uses cross-vehicle perception for vision-based cooperative driving. The model encodes LiDAR information into compact point-based representations that can be transmitted between vehicles via realistic wireless channels.

### Key Features

- **End-to-End Cooperative Driving**: First framework to combine cooperative perception with end-to-end driving
- **Point Transformer Architecture**: Efficient 3D feature encoding for V2V communication
- **Bandwidth Efficient**: 5x smaller bandwidth requirement than prior V2VNet approach
- **Safety Critical Scenarios**: Designed for accident-prone driving situations
- **40% Performance Improvement**: Over ego-only driving models in challenging scenarios

## Project Structure

```
coopernaut/
├── models/                     # Neural network architectures
│   ├── point_transformer.py    # Main point transformer model
│   ├── v2v_model.py            # V2VNet baseline
│   └── transformer_block.py    # Attention mechanism
├── NeuralAgents/               # Driving agents
│   ├── LidarPointTransformerAgent.py  # Main cooperative agent
│   └── LidarV2VAgent.py        # V2V baseline agent
├── training/                   # Training scripts
│   ├── train_point_transformer.py
│   └── eval_point_transformer.py
├── utils/                      # Data processing utilities
├── benchmark/                  # Evaluation scenarios
│   ├── scene6.json            # Overtaking scenario
│   ├── scene8.json            # Left turn scenario
│   └── scene10.json           # Red light violation
├── scripts/                    # Setup and execution scripts
└── notebooks/                  # Analysis and visualization
```

## Quick Start

### Prerequisites

- Python 3.7+
- PyTorch 1.7+
- CARLA 0.9.11
- CUDA-capable GPU (recommended)

### Installation

1. Clone this repository:
```bash
git clone https://github.com/ElhossainEmad568/Grad.git
cd Grad/coopernaut
```

2. Install dependencies:
```bash
pip install -r requirements.txt
```

3. Install MinkowskiEngine:
```bash
pip install MinkowskiEngine
```

### Usage

#### Training Pipeline

1. **Data Collection**:
```bash
bash run_cooperative_point_transformer.sh
# Select: data-train, data-val
```

2. **Behavior Cloning**:
```bash
# Select: bc
```

3. **DAgger Training**:
```bash
# Select: dagger
```

4. **Evaluation**:
```bash
# Select: eval
```

## Evaluation Scenarios

The framework is evaluated on three safety-critical scenarios:

- **Scene 6**: Highway overtaking with oncoming traffic
- **Scene 8**: Intersection left turn with crossing traffic
- **Scene 10**: Emergency braking for red light violations

## Citation

```bibtex
@inproceedings{cui2022coopernaut,
  title={COOPERNAUT: End-to-End Driving with Cooperative Perception for Networked Vehicles},
  author={Cui, Jiaxun and Qiu, Hang and Chen, Dian and Stone, Peter and Zhu, Yuke},
  booktitle={Proceedings of the IEEE/CVF Conference on Computer Vision and Pattern Recognition},
  pages={17252--17262},
  year={2022}
}
```

## License

This project is licensed under the MIT License - see the LICENSE file for details.

## Acknowledgments

- Original COOPERNAUT paper and implementation by UT Austin RPL
- AutoCastSim simulation framework
- CARLA autonomous driving simulator

## Contact

For questions and issues, please open an issue in this repository.
