
import os
import pretty_midi
import numpy as np

# MIDI dataset folder
DATASET_PATH = "dataset/midi_files"

# Store processed music data
music_data = []

# Read all MIDI files
for root, dirs, files in os.walk(DATASET_PATH):
    for file in files:
        if file.endswith((".mid", ".midi")):
            file_path = os.path.join(root, file)

            try:
                midi = pretty_midi.PrettyMIDI(file_path)

                for instrument in midi.instruments:
                    for note in instrument.notes:
                        music_data.append([
                            note.pitch,
                            note.velocity,
                            note.start,
                            note.end
                        ])

                print("Processed:", file)

            except Exception as e:
                print("Error:", file, e)

# Convert data into NumPy array
music_data = np.array(music_data, dtype=np.float32)

# Save processed data
os.makedirs("dataset/processed", exist_ok=True)

np.save("dataset/processed/music_data.npy", music_data)

print("\nData preparation completed!")
print("Total notes:", len(music_data))
print("Data shape:", music_data.shape)
