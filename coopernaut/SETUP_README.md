# COOPERNAUT Project Setup Guide

## Quick Start

This project is now ready for development! Here's what has been configured:

### ✅ Completed Setup

1. **Python Environment**: Configured with Python 3.13.7
2. **Core Dependencies**: Installed PyTorch, NumPy, Matplotlib, Open3D, etc.
3. **Project Structure**: Explored and validated
4. **Basic Testing**: Neural network operations verified

### 📋 Current Status

```
✅ Python environment configured
✅ Core dependencies installed  
✅ Project structure validated
✅ Basic PyTorch functionality verified
⏳ Dataset extraction in progress
⏳ MinkowskiEngine installation pending
⏳ CARLA simulator setup pending
```

## Next Steps (when dataset extraction completes)

### 1. Install MinkowskiEngine

```bash
pip install MinkowskiEngine
```

*Note: This requires compilation and may need CUDA toolkit if using GPU*

### 2. Download CARLA 0.9.11

```bash
# Download from: https://github.com/carla-simulator/carla/releases/tag/0.9.11
# Extract and set environment variable:
export CARLA_ROOT=/path/to/carla_0.9.11
```

### 3. Test with Dataset

```bash
# When dataset extraction is complete, test data loading:
python -c "from utils.point_transformer_loader import get_data_loader; print('Data loading ready!')"
```

### 4. Run Quick Demo

```bash
./scripts/quick_run.sh
```

## Project Overview

**COOPERNAUT** is an end-to-end learning framework for cooperative autonomous driving that uses:

- 🤝 **Cooperative Perception**: Multiple vehicles share sensor information
- 🎯 **Point Transformers**: Advanced 3D point cloud processing
- 📡 **V2V Communication**: Realistic vehicle-to-vehicle networking
- 🚗 **End-to-End Learning**: Direct sensor-to-control mapping

### Key Features

- **40% improvement** over ego-only driving models
- **5x smaller bandwidth** than competing approaches  
- **3 challenging scenarios**: Overtaking, left turns, red light violations
- **CARLA simulation**: Realistic testing environment

## File Structure

```
coopernaut_code/
├── 📁 models/           # Neural network architectures
├── 📁 NeuralAgents/     # Agent implementations  
├── 📁 training/         # Training pipelines
├── 📁 utils/            # Data loaders and utilities
├── 📁 benchmark/        # Evaluation scenarios
├── 📁 notebooks/        # Analysis and visualization
├── 📄 requirements.txt  # Python dependencies
└── 📄 setup.py         # Setup script
```

## Usage Examples

### Train a Model

```bash
# Behavior cloning
bash run_cooperative_point_transformer.sh
# Select: bc

# DAgger training  
bash run_cooperative_point_transformer.sh
# Select: dagger
```

### Evaluate Performance

```bash
bash run_cooperative_point_transformer.sh
# Select: eval
```

### Visualize Data

```python
# In Jupyter notebook
from utils.point_transformer_loader import get_data_loader
from utils.visualizers import lidar_to_bev
```

## Troubleshooting

### Common Issues

1. **MinkowskiEngine compilation errors**
   - Ensure CUDA toolkit is installed
   - Try CPU-only version: `python setup.py install --cpu_only`

2. **CARLA connection issues**
   - Check CARLA_ROOT environment variable
   - Ensure CARLA server is running

3. **Dataset path errors**
   - Update paths in configuration files
   - Check data directory structure

### Support

- 📖 Paper: https://arxiv.org/abs/2205.02222
- 🌐 Website: https://ut-austin-rpl.github.io/Coopernaut/
- 💾 Dataset: https://utexas.box.com/v/coopernaut-dataset

---

🎉 **Ready to explore cooperative autonomous driving!**
