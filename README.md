# 🎵 AI Music Generator

## 📌 Project Description
The **AI Music Generator** is a Python-based project that uses Deep Learning and Artificial Intelligence to generate music automatically from MIDI data.

The project uses a neural network built with TensorFlow and Keras. It learns patterns from MIDI note data and predicts the next musical notes to generate a new MIDI music file.

## 🎯 Project Objectives
- To generate music using Artificial Intelligence.
- To understand how Deep Learning works in music generation.
- To process MIDI files and extract musical features.
- To train a neural network using processed music data.
- To generate new music in MIDI format.

## ✨ Features
- MIDI dataset processing.
- Automatic extraction of musical notes.
- Deep Learning model training.
- Next-note prediction using a neural network.
- Automatic MIDI music generation.
- Saves generated music as a MIDI file.

## 🛠️ Technologies Used
- **Python 3.11**
- **TensorFlow 2.15.1**
- **Keras**
- **NumPy**
- **Pretty MIDI**
- **Visual Studio Code**
- **Git and GitHub**

## 📂 Project Structure

```text
AI-Music-Generator/
│
├── dataset/
│   ├── midi_files/
│   └── processed/
│       └── music_data.npy
│
├── models/
│   └── music_generator.keras
│
├── output/
│   └── generated_music.mid
│
├── prepare_data.py
├── train_model.py
├── generate_music.py
├── README.md
└── .gitignore
```

## 📊 Dataset
This project uses the **MAESTRO MIDI Dataset**.

The dataset contains MIDI music files that are used to extract musical notes and train the neural network.

Processed dataset information:
- Total extracted notes: 788,781
- Features: Pitch, Velocity, Start Time and End Time.
- Processed data file: `music_data.npy`

Dataset source: https://magenta.tensorflow.org/datasets/maestro

## ⚙️ Installation

### Step 1: Clone the Repository

```bash
git clone https://github.com/dipaliwaman038-cyber/AI-Music-Generator.git
```

### Step 2: Open the Project Folder

```bash
cd AI-Music-Generator
```

### Step 3: Create a Virtual Environment

```bash
python -m venv .venv
```

### Step 4: Activate the Environment (Windows)

```powershell
.venv\Scripts\activate
```

### Step 5: Install Required Libraries

```bash
pip install tensorflow==2.15.1 numpy pretty_midi
```

## ▶️ How to Run the Project

Run the following Python files in the given order.

### 1. Prepare Dataset

```bash
python prepare_data.py
```

This program reads MIDI files, extracts musical note features and stores the processed data in `dataset/processed/music_data.npy`.

### 2. Train the Model

```bash
python train_model.py
```

This program trains the neural network using the processed music data and saves the trained model in `models/music_generator.keras`.

### 3. Generate Music

```bash
python generate_music.py
```

This program uses the trained model to predict musical notes and generate a new MIDI file.

## 🎼 Output
The generated music is saved automatically at:

```text
output/generated_music.mid
```

You can open this MIDI file using compatible MIDI players or music software.

## 🚀 Future Improvements
- Improve the quality of generated music.
- Generate music with better rhythm and timing.
- Train the model using a larger MIDI dataset.
- Experiment with LSTM and other advanced neural network architectures.
- Generate music in different musical styles.

## 👨‍💻 Author
**Dipali Waman**

GitHub: https://github.com/dipaliwaman038-cyber

## 📜 Conclusion
This project demonstrates how Artificial Intelligence and Deep Learning can be used for automatic music generation. It provides practical experience in Python programming, MIDI data processing, neural network training and music generation.